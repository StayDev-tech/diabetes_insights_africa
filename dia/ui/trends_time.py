"""Trends & Demographics, view 1: change over time for a country, a few countries, a sub-region or all of Africa."""
from functools import partial

import pandas as pd
import streamlit as st

from dia import charts, exports, methods, schema
from dia.charts import style
from dia.i18n import t
from dia.i18n.format import percent, period
from dia.i18n.sentences import change_sentence
from dia.ui import components as ui
from dia.ui import explore_compare, layout, state


def show(data, names):
    chosen = st.session_state
    st.segmented_control(t("trends.scope"), state.SCOPES, format_func=lambda code: t(f"trends.scope.{code}"), required=True, key="scope", persist_state="session")
    countries = _countries(data, names)
    if not countries:
        return
    ui.filters("indicator", "estimate_type", "period")
    start, end = chosen.period
    if start == end:
        layout.note(t("trends.same_year"))
        return
    if chosen.scope != "country":
        ui.crude_note()
    if chosen.scope == "country":
        _one_country(data.country, countries[0], names)
    elif chosen.scope == "countries":
        explore_compare.over_time(data.country, countries, names, explore_compare.colour_slots(countries), chosen.period)
    else:
        _group(data.country, countries, names)
    layout.note(t("trends.smooth"))
    _changes(data.country, countries, names)
    if chosen.scope == "country":
        ui.profile_link()


def _countries(data, names):
    """The countries of the chosen scope, or none when the visitor still has to choose."""
    scope, reference = st.session_state.scope, data.reference
    if scope == "country":
        ui.country_search(names, "trends", "filter.country.choose")
        if not st.session_state.country:
            layout.note(t("trends.empty.country"))
            return []
        return [st.session_state.country]
    if scope == "countries":
        countries = list(explore_compare.choose(names))
        if len(countries) < 2:
            layout.note(t("compare.empty"))
            return []
        return countries
    if scope == "subregion":
        regions = [key for key, _ in schema.SUBREGIONS.values()]
        if st.session_state.get("subregion") is None:
            st.session_state.subregion = regions[0]
        region = st.selectbox(t("filter.subregion"), regions, key="subregion", persist_state="session", format_func=lambda key: t(f"subregion.{key}"))
        reference = reference[reference["m49_subregion_key"] == region]
    return list(reference["iso3"])


def _one_country(table, country, names):
    chosen = st.session_state
    by_sex = {sex: methods.over_time(table, chosen.indicator, sex, chosen.estimate_type, country, chosen.period) for sex in schema.SEXES}
    layout.note(*(change_sentence(sex, *(part for year in chosen.period for part in
                                         (year, methods.one(table, chosen.indicator, sex, year, chosen.estimate_type, country)))) for sex in schema.SEXES))
    both = pd.concat(by_sex.values())
    shown = both[["value", "lower", "upper"]].copy()
    shown.insert(0, t("table.year"), both["year"].astype(str))
    shown.insert(0, t("table.sex"), ui.sex_names(both))
    ui.chart(partial(charts.trend, by_sex, chosen.estimate_type, limits=style.value_range(*by_sex.values())), f"trends_{country}",
             f"{names[country]} \u00b7 {ui.chart_title()}", ui.subtitle(year=period(*chosen.period)), "guide.trend", table=shown, legend="sexes",
             csv=partial(exports.estimates, both, ui.official_names(), chosen.indicator, chosen.estimate_type))


def _group(table, countries, names):
    """One panel per sex: a thin line for each country and the median of the country estimates."""
    chosen, (start, end) = st.session_state, st.session_state.period
    layout.note(t("method.equal_weight.africa" if chosen.scope == "africa" else "method.equal_weight"), t("method.no_interval"))
    groups = {sex: methods.all_over_time(table, chosen.indicator, sex, chosen.estimate_type, countries, chosen.period) for sex in schema.SEXES}
    limits = (0, max(rows["value"].max() for rows in groups.values()) * 105)  # the same for both panels, in percent
    for column, (sex, rows) in zip(st.columns(2, gap="medium"), groups.items(), strict=True):
        medians, pairs = methods.median_by_year(rows), _pairs(table, sex, countries)
        risen = pairs["difference"] > 0
        summary = t("trends.group.summary", n=len(countries), start_year=start, end_year=end, start=percent(medians[start]), end=percent(medians[end]),
                    risen=int(risen.sum()), apart=int((risen & ~pairs["overlap"]).sum()))
        with column:
            ui.chart(partial(charts.trend_group, rows, medians, names, chosen.estimate_type, limits=limits, highlight=chosen.country), f"trends_{sex}",
                     ui.chart_title(), ui.subtitle(sex, period(start, end)), "guide.group", summary, legend="median",
                     csv=partial(exports.estimates, rows, ui.official_names(), chosen.indicator, chosen.estimate_type))


def _pairs(table, sex, countries):
    chosen = st.session_state
    rows = (methods.by_country(table, chosen.indicator, sex, year, chosen.estimate_type) for year in chosen.period)
    return methods.pair(*(one_year[one_year["iso3"].isin(countries)] for one_year in rows))


def _changes(table, countries, names):
    chosen, (start, end) = st.session_state, st.session_state.period
    st.header(t("trends.change", start=start, end=end), anchor=False)
    sexes = schema.SEXES
    if len(countries) > state.MAX_COMPARED:  # a long table: one sex at a time
        sexes = [st.segmented_control(t("filter.sex"), schema.SEXES, format_func=lambda sex: t(f"common.sex.{sex}"), required=True, key="sex", persist_state="session")]
    pairs = pd.concat([_pairs(table, sex, countries).assign(sex=sex) for sex in sexes], ignore_index=True)
    if len(countries) > state.MAX_COMPARED:
        pairs = pairs.sort_values(["difference", "iso3"], ascending=[False, True]).reset_index(drop=True)
    layout.block("dia-context", ui.subtitle(sexes[0] if len(sexes) == 1 else None, period(start, end)))
    leading = {t("table.country"): pairs["iso3"].map(names)} | ({t("table.sex"): ui.sex_names(pairs)} if len(sexes) > 1 else {})
    ui.comparison_table(pairs, leading, str(start), str(end), t("table.change"))
    layout.block("dia-source", t("trends.change.note"), t("chart.source_short"))
    ui.downloads("change", t("trends.change", start=start, end=end), ui.subtitle(sexes[0] if len(sexes) == 1 else None, period(start, end)),
                 partial(exports.comparison, pairs, ui.official_names(), chosen.indicator, chosen.estimate_type, start, end, sex=pairs["sex"]))

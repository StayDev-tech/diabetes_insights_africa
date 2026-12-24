"""Explore Africa, view 3: two to five countries side by side."""
from functools import partial

import pandas as pd
import streamlit as st

from dia import charts, exports, methods, schema
from dia.charts import style
from dia.i18n import t
from dia.i18n.format import period
from dia.i18n.lookup import language
from dia.i18n.sentences import highest_and_lowest
from dia.ui import components as ui
from dia.ui import layout, state

PERIOD = (schema.YEARS[0], schema.YEARS[-1])


def choose(names):
    key = f"compare_{language()}"
    st.session_state[key] = list(st.session_state.compare)

    def changed():
        st.session_state.compare = tuple(st.session_state[key])

    st.multiselect(t("compare.countries"), **ui.country_options(names), key=key, max_selections=state.MAX_COMPARED,
                   placeholder=t("filter.country.placeholder"), on_change=changed)
    return st.session_state.compare


def colour_slots(countries):
    """A country keeps its colour when another one is added or removed."""
    slots = {code: slot for code, slot in st.session_state.get("compare_slots", {}).items() if code in countries}
    for code in countries:
        if code not in slots:
            slots[code] = min(set(range(state.MAX_COMPARED)) - set(slots.values()))
    st.session_state.compare_slots = slots
    return slots


def show(data, names):
    chosen = st.session_state
    countries = choose(names)
    slots = colour_slots(countries)
    if len(countries) == state.MAX_COMPARED:
        layout.block("dia-source", t("compare.limit"))
    if len(countries) < 2:
        layout.note(t("compare.empty"))
        return
    ui.filters("indicator", "estimate_type", "sex", "year")
    ui.crude_note()
    _one_year(data.country, countries, names)
    st.header(t("compare.trends"), anchor=False)
    over_time(data.country, countries, names, slots, PERIOD, chosen.year)


def _one_year(table, countries, names):
    chosen, others = st.session_state, [sex for sex in schema.SEXES if sex != st.session_state.sex]
    by_sex = {}
    for sex in (chosen.sex, *others):  # the chosen sex comes first: it decides the order of the countries
        rows = methods.by_country(table, chosen.indicator, sex, chosen.year, chosen.estimate_type)
        by_sex[sex] = rows[rows["iso3"].isin(countries)].reset_index(drop=True)
    estimates = {sex: {code: methods.one(table, chosen.indicator, sex, chosen.year, chosen.estimate_type, code) for code in countries} for sex in schema.SEXES}
    summary = highest_and_lowest(chosen.sex, chosen.year, estimates[chosen.sex], names)
    both = pd.concat(by_sex.values())
    shown = both[["value", "lower", "upper"]].copy()
    shown.insert(0, t("table.sex"), ui.sex_names(both))
    shown.insert(0, t("table.country"), both["iso3"].map(names))
    ui.chart(partial(charts.country_dots, by_sex, names, chosen.estimate_type, limits=style.value_range(*by_sex.values())), "compare_year", ui.chart_title(),
             f"{ui.subtitle()} \u00b7 {t(f'compare.order.{chosen.sex}')}", "guide.dots", summary, shown, legend="sexes",
             csv=partial(exports.estimates, both, ui.official_names(), chosen.indicator, chosen.estimate_type))


def _series_table(series, names):
    rows = pd.concat(series)
    shown = rows[["value", "lower", "upper"]].copy()
    for position, (title, column) in enumerate(((t("table.country"), rows["iso3"].map(names)), (t("table.sex"), ui.sex_names(rows)),
                                                (t("table.year"), rows["year"].astype(str)))):
        shown.insert(position, title, column)
    return shown


def over_time(table, countries, names, slots, span, marked_year=None):
    """One small chart per country, or all of them in one. Also used by Trends & Demographics."""
    chosen = st.session_state
    layouts = ("separate", "overlaid")
    how = st.segmented_control(t("compare.layout"), layouts, format_func=lambda code: t(f"compare.layout.{code}"), default="separate", required=True,
                               key="compare_layout", persist_state="session")
    series = {code: {sex: methods.over_time(table, chosen.indicator, sex, chosen.estimate_type, code, span) for sex in schema.SEXES} for code in countries}
    if how == "overlaid":
        lines = {code: series[code][chosen.sex] for code in countries}
        ui.chart(partial(charts.trend_overlay, lines, names, slots, chosen.estimate_type), "compare_overlay",
                 ui.chart_title(), ui.subtitle(chosen.sex, period(*span)), "guide.trend",
                 table=_series_table(list(lines.values()), names),
                 csv=partial(exports.estimates, pd.concat(lines.values()), ui.official_names(), chosen.indicator, chosen.estimate_type))
        return
    limits = style.value_range(*(rows for by_sex in series.values() for rows in by_sex.values()))
    for start in range(0, len(countries), 3):
        for column, code in zip(st.columns(3, gap="medium"), countries[start:start + 3], strict=False):
            with column:
                ui.chart(partial(charts.trend, series[code], chosen.estimate_type, limits=limits, year=marked_year, height=260), f"compare_{code}",
                         names[code], f"{ui.chart_title()} \u00b7 {ui.subtitle(year=period(*span))}", image_height=520)
    every = [rows for code in countries for rows in series[code].values()]
    ui.explanations("guide.trend", _series_table(every, names))
    ui.downloads("compare_trends", ui.chart_title(), ui.subtitle(year=period(*span)),
                 partial(exports.estimates, pd.concat(every), ui.official_names(), chosen.indicator, chosen.estimate_type))

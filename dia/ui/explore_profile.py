"""Explore Africa, view 2: everything essential about one country. Women and men are always shown apart."""
from functools import partial

import pandas as pd
import streamlit as st

from dia import charts, exports, methods, schema, settings
from dia.charts import style
from dia.i18n import t
from dia.i18n.format import EN_DASH, percent, period, with_interval
from dia.i18n.sentences import change_sentence
from dia.ui import components as ui
from dia.ui import layout, state

EXAMPLES = ("CMR", "KEN", "MAR")
FIRST, LAST = schema.YEARS[0], schema.YEARS[-1]


def show(data, names):
    chosen = st.session_state
    with st.container(key="profile_search"):
        ui.country_search(names, "profile")
    if not chosen.country:
        layout.note(t("profile.empty"))
        with st.container(horizontal=True):
            for code in EXAMPLES:
                st.button(names[code], key=f"example_{code}", on_click=state.open_country, args=(code,))
        return
    country, name = chosen.country, names[chosen.country]
    region = data.reference.set_index("iso3").at[country, "m49_subregion_key"]
    st.header(name, anchor=False)
    layout.block("dia-context", t(f"subregion.{region}"))
    if country == "SSD":
        layout.note(t("profile.south_sudan"))
    ui.filters("estimate_type", "year")
    _latest(data.country, country, name)
    _trend(data.country, country, name)
    _crude_and_standardised(data.country, country)
    _neighbours(data.country, country, name, names, region)
    with st.container(horizontal=True, key="profile_downloads"):
        ui.pdf_button(data, country, chosen.year, chosen.estimate_type)
        if settings.CSV_DOWNLOADS_ENABLED:
            rows = data.country[data.country["iso3"] == country]
            ui.data_button(partial(exports.full_table, rows, ui.official_names()), f"country_{country}", t("download.country.contents", country=name), t("download.country", country=name))
    with st.container(horizontal=True, key="profile_links"):
        st.button(t("profile.compare"), key="add_to_compare", icon=":material/compare_arrows:", on_click=state.compare_country, args=(country,))
        st.page_link("app_pages/trends_demographics.py", label=t("profile.trends"), icon=":material/show_chart:")


def _latest(table, country, name):
    chosen, items = st.session_state, []
    for indicator in state.INDICATORS:
        for sex in schema.SEXES:
            value, lower, upper = methods.one(table, indicator, sex, chosen.year, chosen.estimate_type, country)
            items.append((f"{t(f'indicator.{indicator}.card')} \u00b7 {t(f'common.sex.{sex}')} \u00b7 {chosen.year}",
                          f"{t(f'estimate_type.{chosen.estimate_type}.name')}, {t(f'indicator.{indicator}.ages')}",
                          percent(value), t("card.interval", interval=f"{percent(lower)} {EN_DASH} {percent(upper)}"), sex))
    ui.cards(*items)


def _trend(table, country, name):
    chosen = st.session_state
    st.header(t("profile.trend", start=FIRST), anchor=False)
    ui.filters("indicator")
    by_sex = {sex: methods.over_time(table, chosen.indicator, sex, chosen.estimate_type, country) for sex in schema.SEXES}
    sentences = [change_sentence(sex, FIRST, methods.one(table, chosen.indicator, sex, FIRST, chosen.estimate_type, country),
                                 LAST, methods.one(table, chosen.indicator, sex, LAST, chosen.estimate_type, country)) for sex in schema.SEXES]
    layout.note(*sentences)
    both = pd.concat(by_sex.values())
    shown = both[["value", "lower", "upper"]].copy()
    shown.insert(0, t("table.year"), both["year"].astype(str))
    shown.insert(0, t("table.sex"), ui.sex_names(both))
    ui.chart(partial(charts.trend, by_sex, chosen.estimate_type, limits=style.value_range(*by_sex.values()), year=chosen.year), f"trend_{country}",
             f"{name} \u00b7 {ui.chart_title()}", ui.subtitle(year=period(FIRST, LAST)), "guide.trend", table=shown, legend="sexes")


def _crude_and_standardised(table, country):
    """Prevalence only: this is where the two estimate types are explained (docs/methodology.md, 12.1)."""
    year = st.session_state.year
    with st.expander(t("profile.types.title", year=year)):
        rows = []
        for sex in schema.SEXES:
            crude, standardised = (methods.one(table, "prevalence", sex, year, kind, country) for kind in ("crude", "age_standardised"))
            rows.append({t("table.sex"): t(f"common.sex.{sex}"), t("estimate_type.crude.name"): with_interval(*crude),
                         t("estimate_type.age_standardised.name"): with_interval(*standardised)})
            side = "younger" if crude.value < standardised.value else "older"
            st.write(t(f"profile.types.{side}", sex=t(f"common.sex.{sex}"), crude=percent(crude.value), standardised=percent(standardised.value)))
        st.dataframe(pd.DataFrame(rows), hide_index=True)
        st.write(t("estimate_type.help"))


def _neighbours(table, country, name, names, region):
    chosen = st.session_state
    st.header(t("profile.context", subregion=t(f"subregion.{region}")), anchor=False)
    groups = {}
    columns = ["value", "lower", "upper"]
    for sex in schema.SEXES:
        rows = methods.by_country(table, chosen.indicator, sex, chosen.year, chosen.estimate_type)
        groups[sex] = rows[rows["m49_subregion_key"] == region].reset_index(drop=True)
    limits = (0, style.value_range(*groups.values())[1])  # from zero, so that a narrow screen still shows two ticks
    for column, (sex, rows) in zip(st.columns(2, gap="medium"), groups.items(), strict=True):
        summary = methods.summarise(rows)
        shown = rows[columns].copy()
        shown.insert(0, t("table.country"), rows["iso3"].map(names))
        own = rows.set_index("iso3").loc[country]
        with column:
            ui.chart(partial(charts.country_dots, {sex: rows}, names, chosen.estimate_type, limits=limits, highlight=country, median=summary.median), f"context_{country}_{sex}", ui.chart_title(),
                     ui.subtitle(sex), "guide.context", t("profile.context.summary", country=name, value=with_interval(own["value"], own["lower"], own["upper"]),
                                                         median=percent(summary.median), n=summary.n), shown, legend="median",
                     csv=partial(exports.estimates, rows, ui.official_names(), chosen.indicator, chosen.estimate_type))
    layout.block("dia-source", t("method.equal_weight"), t("method.no_interval"))

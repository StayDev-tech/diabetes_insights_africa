"""Trends & Demographics, view 3: the 15 age groups of one country."""
from functools import partial

import pandas as pd
import streamlit as st

from dia import charts, exports, methods, schema
from dia.charts import style
from dia.i18n import t
from dia.i18n.format import age_group, with_interval
from dia.ui import components as ui
from dia.ui import layout


def show(data, names):
    chosen = st.session_state
    ui.country_search(names, "ages", "filter.country.choose")
    if not chosen.country:
        layout.note(t("ages.empty"))
        return
    ui.filters("indicator", "year")
    other = st.selectbox(t("ages.other_year"), schema.YEARS[::-1], index=None, key="other_year", persist_state="session", placeholder=t("subregions.none"))
    layout.note(t("ages.nature"), *([t("ages.treated")] if chosen.indicator == "treated" else []))
    years = [chosen.year] + ([other] if other and other != chosen.year else [])
    profiles = {year: {sex: methods.by_age(data.age, chosen.indicator, sex, year, chosen.country) for sex in schema.SEXES} for year in sorted(years)}
    limits = style.value_range(*(rows for by_sex in profiles.values() for rows in by_sex.values()))
    for column, (year, by_sex) in zip(st.columns(len(profiles), gap="medium"), profiles.items(), strict=True):
        with column:
            _profile(by_sex, chosen.country, names[chosen.country], year, limits)
    layout.block("dia-source", t("ages.widths"))
    ui.profile_link()


def _profile(by_sex, country, name, year, limits):
    highest = {sex: rows.loc[rows["value"].idxmax()] for sex, rows in by_sex.items()}
    summary = " ".join(t("ages.highest", sex=t(f"common.sex.{sex}"), age=age_group(row["age_group"]), value=with_interval(row["value"], row["lower"], row["upper"]))
                       for sex, row in highest.items())
    both = pd.concat(by_sex.values())
    shown = both[["value", "lower", "upper"]].copy()
    shown.insert(0, t("table.age"), both["age_group"].astype(str).map(age_group))
    shown.insert(0, t("table.sex"), ui.sex_names(both))
    ui.chart(partial(charts.age_profile, by_sex, name, limits=limits), f"ages_{country}_{year}", f"{name} \u00b7 {ui.chart_title()}",
             " \u00b7 ".join((t("common.sex.each"), str(year), t("ages.estimate"))), "guide.ages", summary, shown, legend="sexes",
             csv=partial(exports.estimates, both, ui.official_names(), st.session_state.indicator))

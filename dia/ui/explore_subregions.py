"""Explore Africa, view 4: the five M49 sub-regions, described by the estimates of their countries."""
from functools import partial

import pandas as pd
import streamlit as st

from dia import charts, exports, methods, schema
from dia.charts import style
from dia.i18n import t
from dia.i18n.format import percent
from dia.ui import components as ui
from dia.ui import layout


def show(data, names):
    chosen, phone = st.session_state, layout.on_phone()
    ui.filters("indicator", "estimate_type", *(["sex"] if phone else []), "year")  # a phone shows one sex at a time
    layout.note(t("method.equal_weight"), t("method.no_interval"))
    regions = [key for key, _ in schema.SUBREGIONS.values()]
    highlight = st.selectbox(t("subregions.highlight"), regions, index=None, key="subregion", persist_state="session", placeholder=t("subregions.none"),
                             format_func=lambda key: t(f"subregion.{key}"))
    by_sex = {sex: methods.by_country(data.country, chosen.indicator, sex, chosen.year, chosen.estimate_type) for sex in schema.SEXES}
    limits = style.value_range(*by_sex.values())
    shown = {chosen.sex: by_sex[chosen.sex]} if phone else by_sex
    for column, (sex, rows) in zip(st.columns(1 if phone else 2, gap="medium"), shown.items(), strict=True):
        summaries = {key: methods.summarise(rows[rows["m49_subregion_key"] == key]) for key in regions}
        medians = {key: summary.median for key, summary in summaries.items()}
        key = f"strip_{sex}"
        with column:
            ui.chart(partial(charts.subregion_strip, rows, medians, names, chosen.estimate_type, limits=limits, highlight=highlight), key, ui.chart_title(),
                     ui.subtitle(sex), "guide.strip", legend="median", on_select=lambda key=key: ui.clicked_country(key, names),
                     csv=partial(exports.estimates, rows, ui.official_names(), chosen.indicator, chosen.estimate_type))
            st.dataframe(pd.DataFrame([{
                t("table.subregion"): t(f"subregion.{region}"), t("table.countries"): s.n, t("table.median"): percent(s.median),
                t("table.lowest"): f"{percent(s.lowest)} ({names[s.lowest_country]})", t("table.highest"): f"{percent(s.highest)} ({names[s.highest_country]})",
            } for region, s in summaries.items()]), hide_index=True, key=f"summary_{sex}")
            ui.downloads(f"subregions_{sex}", t("subregions.contents"), ui.subtitle(sex),
                         partial(exports.subregion_medians, {(region, sex): s for region, s in summaries.items()}, chosen.indicator, chosen.estimate_type, chosen.year))

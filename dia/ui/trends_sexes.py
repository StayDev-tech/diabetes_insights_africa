"""Trends & Demographics, view 2: the difference between women and men in each country."""
from functools import partial

import streamlit as st

from dia import charts, exports, methods, schema
from dia.i18n import t
from dia.ui import components as ui
from dia.ui import layout


def _first_region():
    """On a phone the chart starts with one sub-region: 54 countries would be too long to read."""
    if region := st.session_state.get("subregion"):
        return region
    return next(iter(schema.SUBREGIONS.values()))[0] if layout.on_phone() else None


def show(data, names):
    chosen = st.session_state
    ui.filters("indicator", "estimate_type", "year")
    ui.crude_note()
    layout.note(t("sexes.apart"))
    if "sexes_subregion" not in chosen:
        chosen.sexes_subregion = _first_region()
    region = st.selectbox(t("filter.subregion"), [key for key, _ in schema.SUBREGIONS.values()], index=None, key="sexes_subregion", persist_state="session",
                          placeholder=t("subregion.all"), format_func=lambda key: t(f"subregion.{key}"))
    rows = [methods.by_country(data.country, chosen.indicator, sex, chosen.year, chosen.estimate_type) for sex in schema.SEXES]
    if region:
        rows = [one_sex[one_sex["m49_subregion_key"] == region] for one_sex in rows]
    pairs = methods.pair(*rows)  # women in _a, men in _b
    pairs["difference"] = -pairs["difference"]  # women minus men
    pairs = pairs.sort_values(["difference", "iso3"], ascending=[False, True]).reset_index(drop=True)
    women = pairs["difference"] > 0
    summary = t("sexes.summary", year=chosen.year, women=int(women.sum()), men=int((pairs["difference"] < 0).sum()), n=len(pairs), apart=int((~pairs["overlap"]).sum()))
    ui.chart(partial(charts.women_and_men, pairs, names, chosen.year, chosen.estimate_type), "sexes", ui.chart_title(),
             f"{ui.subtitle()} \u00b7 {t('sexes.order')}", "guide.sexes", summary, legend="sexes", screen={"compact": layout.on_phone()},
             csv=partial(exports.comparison, pairs, ui.official_names(), chosen.indicator, chosen.estimate_type, "women", "men", year=chosen.year))
    st.header(t("sexes.table"), anchor=False)
    ui.comparison_table(pairs, {t("table.country"): pairs["iso3"].map(names)}, t("common.sex.women"), t("common.sex.men"), t("table.women_minus_men"))
    layout.block("dia-source", t("sexes.table.note"), t("chart.source_short"))

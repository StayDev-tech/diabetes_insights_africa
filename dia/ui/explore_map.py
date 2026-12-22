"""Explore Africa, view 1: the map and the list that gives the same information as text."""
import streamlit as st

from dia import charts, methods, schema
from dia.i18n import t
from dia.ui import components as ui
from dia.ui import layout, state, tokens


def show(data, names):
    chosen, mode = st.session_state, layout.theme_mode()
    ui.filters("indicator", "estimate_type", "sex", "year")
    rows = methods.by_country(data.country, chosen.indicator, chosen.sex, chosen.year, chosen.estimate_type)
    context = ui.subtitle(chosen.sex)
    with st.container(key="map_row"):
        left, right = st.columns([1.9, 1], gap="medium")
        with left.container(key="panel_map"):
            ui.heading(t("map.title", indicator=ui.chart_title()), context)
            st.plotly_chart(charts.africa_map(rows, names, chosen.indicator, chosen.estimate_type, mode, chosen.country), theme=None, key="map",
                            config=ui.CHART_CONFIG, alt=t("map.alt"), on_select=lambda: ui.clicked_country("map", names), selection_mode="points")
            ui.class_legend(chosen.indicator, tokens.RAMP[mode], methods.CLASS_STEP[chosen.indicator], tokens.colours_of(mode)["no-data"])
            layout.block("dia-source", t("map.hint"), t("map.boundaries"), t("chart.source_short"))
        with right.container(key="panel_list"):
            _country_list(rows, names, context)


def _country_list(rows, names, context):
    ui.heading(t("list.title"), context)
    ui.country_search(names, "map")
    regions = [key for key, _ in schema.SUBREGIONS.values()]
    region = st.selectbox(t("filter.subregion"), regions, index=None, key="subregion", persist_state="session", placeholder=t("subregion.all"),
                          format_func=lambda key: t(f"subregion.{key}"))
    if region:
        rows = rows[rows["m49_subregion_key"] == region].reset_index(drop=True)
    codes = list(rows["iso3"])

    def open_row():
        if picked := st.session_state.country_list.selection.rows:
            state.open_country(codes[picked[0]])

    table = rows[["value", "lower", "upper"]].copy()
    table.insert(0, t("table.country"), rows["iso3"].map(names))
    table[t("table.subregion")] = rows["m49_subregion_key"].map(lambda key: t(f"subregion.{key}"))
    ui.estimates_table(table, key="country_list", on_select=open_row, height=400, last=t("table.subregion"))
    layout.block("dia-source", t("list.hint"), t("list.order"))

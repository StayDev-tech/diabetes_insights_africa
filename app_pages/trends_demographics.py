"""Trends & Demographics: change over time, women and men, age groups. Only the chosen view runs."""
import streamlit as st

from dia.data.loader import load
from dia.i18n import t
from dia.i18n.countries import country_names
from dia.i18n.format import period
from dia.ui import layout, state, trends_ages, trends_sexes, trends_time

SHOW = {"time": trends_time.show, "sexes": trends_sexes.show, "ages": trends_ages.show}

data, chosen = load(), st.session_state
view = chosen.trend_view
st.title(t("trends.title"), anchor=False)
layout.context_bar(data.reference, both_sexes=True, country=view == "ages" or (view == "time" and chosen.scope == "country"),
                   when=period(*chosen.period) if view == "time" else None, estimate=t("ages.estimate") if view == "ages" else None)
st.segmented_control(t("explore.view"), state.TREND_VIEWS, format_func=lambda code: t(f"trends.view.{code}"), required=True, key="trend_view",
                     persist_state="session", label_visibility="collapsed")
SHOW[view](data, country_names(data.reference))

"""Explore Africa: map, country profile, comparison and sub-regions. Only the chosen view runs."""
import streamlit as st

from dia.data.loader import load
from dia.i18n import t
from dia.i18n.countries import country_names
from dia.ui import explore_compare, explore_map, explore_profile, explore_subregions, layout, state

SHOW = {"map": explore_map.show, "profile": explore_profile.show, "compare": explore_compare.show, "subregions": explore_subregions.show}

data = load()
view = st.session_state.view
st.title(t("explore.title"), anchor=False)
layout.context_bar(data.reference, both_sexes=view != "map" and not (view == "subregions" and layout.on_phone()), country=view in ("map", "profile"), indicator=view != "profile")
st.segmented_control(t("explore.view"), state.VIEWS, format_func=lambda code: t(f"explore.view.{code}"), required=True, key="view",
                     persist_state="session", label_visibility="collapsed")
SHOW[view](data, country_names(data.reference))

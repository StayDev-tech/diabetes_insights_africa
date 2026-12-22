"""Explore Africa: map, country profile, comparison and sub-regions (content: M3)."""
import streamlit as st

from dia.data.loader import load
from dia.i18n import t
from dia.ui import layout

st.title(t("explore.title"), anchor=False)
layout.context_bar(load().reference)
layout.note(t("msg.under_construction"), t("explore.planned"))

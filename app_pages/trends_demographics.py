"""Trends & Demographics: time, sex and age (content: M4)."""
import streamlit as st

from dia.data.loader import load
from dia.i18n import t
from dia.ui import layout

st.title(t("trends.title"), anchor=False)
layout.context_bar(load().reference)
layout.note(t("msg.under_construction"), t("trends.planned"))

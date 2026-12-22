"""About the Data: source, terms of use and quality checks. The full content arrives with M5."""
import streamlit as st

from dia import settings
from dia.data.loader import load
from dia.i18n import t
from dia.i18n.format import count, full_date
from dia.ui import layout

manifest = load().manifest

st.title(t("about.title"), anchor=False)
layout.note(t("msg.under_construction"), t("about.planned"))

st.header(t("about.attribution.title"), anchor=False)
layout.attribution()
st.write(settings.NCD_RISC_CITATION)

st.header(t("about.quality.title"), anchor=False)
st.write(t("about.quality.text", n=count(len(manifest["checks"])), values=count(manifest["values_compared_with_raw"]),
           date=full_date(manifest["raw_files"][0]["download_date"])))

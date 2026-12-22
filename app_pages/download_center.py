"""Download Center. The files themselves arrive with M5."""
import streamlit as st

from dia import settings
from dia.i18n import t
from dia.ui import layout

st.title(t("downloads.title"), anchor=False)
layout.note(t("msg.under_construction"), t("downloads.planned"))
st.header(t("about.attribution.title"), anchor=False)
layout.attribution()
st.link_button(t("downloads.original_files"), settings.NCD_RISC_DOWNLOAD_URL, icon=":material/open_in_new:")

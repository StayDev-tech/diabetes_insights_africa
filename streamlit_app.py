"""Entry point of DIA. Run from the repository root:  streamlit run streamlit_app.py

Streamlit runs this file from top to bottom after every click.
"""
import logging

import streamlit as st

from dia.data.loader import DataNotReady, load
from dia.i18n import language, t
from dia.i18n.lookup import using
from dia.ui import layout, state

# Address of each section (the same in every language) and its file.
SECTIONS = {
    "overview": "app_pages/overview.py",
    "explore": "app_pages/explore_africa.py",
    "trends": "app_pages/trends_demographics.py",
    "downloads": "app_pages/download_center.py",
    "about": "app_pages/about_data.py",
}

state.start_language()
page = st.navigation(
    [st.Page(file, title=t(f"nav.{path}"), url_path=path, default=path == "overview") for path, file in SECTIONS.items()],
    position="top",
)
st.set_page_config(page_title=f"{page.title} \u00b7 DIA", page_icon=layout.logo(192), layout="wide")
st.logo(layout.logo(384), size="large")
layout.styles()
layout.top_controls(SECTIONS)

try:
    data = load()
except DataNotReady as error:
    logging.getLogger("dia.data").error("Processed data not ready: %s", error)
    data = None

if data is None:
    layout.note(t("msg.error.data_not_ready"))
else:
    state.start_selections(set(data.reference["iso3"]))
    try:
        with using(language()):  # read the language once, not again for each of the thousands of texts of a chart
            page.run()
    except Exception:  # last safety net: the visitor sees a translated message, the terminal the details
        logging.getLogger("dia").exception("Error in page %s", page.url_path)
        layout.note(t("msg.error.unexpected"))

layout.footer(data.manifest if data else None)
state.write_address()

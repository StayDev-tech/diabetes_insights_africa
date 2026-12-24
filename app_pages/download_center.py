"""Download Center: the complete tables, their documentation, and how to cite them."""
from functools import partial

import streamlit as st

from dia import exports, settings
from dia.data.loader import load
from dia.i18n import language, t
from dia.i18n.countries import country_names
from dia.i18n.format import count
from dia.ui import components as ui
from dia.ui import layout, state

data, names = load(), ui.official_names()
st.title(t("downloads.title"), anchor=False)
st.write(t("downloads.intro"))

if settings.CSV_DOWNLOADS_ENABLED:
    st.header(t("downloads.tables"), anchor=False)
    tables = (("country_estimates", partial(exports.full_table, data.country, names), len(data.country)),
              ("age_specific_estimates", partial(exports.full_table, data.age, names), len(data.age)),
              ("countries_africa", partial(exports.reference_table, data.reference), len(data.reference)))
    for column, (name, build, rows) in zip(st.columns(3, gap="medium"), tables, strict=True):
        with column.container(border=True, height="stretch", key=f"card_{name}"):
            st.subheader(t(f"downloads.{name}.title"), anchor=False)
            st.write(t(f"downloads.{name}.text"))
            layout.block("dia-source", t("downloads.format", rows=count(rows)))
            ui.data_button(build, name, t(f"downloads.{name}.text"), t("downloads.button", name=t(f"downloads.{name}.title")))
    layout.block("dia-source", t("downloads.views"))
else:
    layout.note(t("downloads.closed"))

if exports.images_available():
    st.header(t("pdf.title"), anchor=False)
    st.write(t("pdf.text"))
    with st.container(key="profile_file"):
        ui.country_search(country_names(data.reference), "downloads", "filter.country.choose")
        if st.session_state.country:  # the latest year, age-standardised: the selections made in other sections are not visible here
            ui.pdf_button(data, st.session_state.country, state.DEFAULTS["year"], state.DEFAULTS["estimate_type"])
        else:
            layout.block("dia-source", t("pdf.choose"))

st.header(t("downloads.documentation"), anchor=False)
st.write(t("downloads.documentation.text"))
with st.container(horizontal=True, key="documentation_links"):
    st.download_button(t("downloads.documentation.button"), exports.documentation(data.manifest, language()).encode("utf-8-sig"), ui.file_name("documentation", ".txt"),
                       "text/plain", key="documentation", icon=":material/description:", on_click="ignore")
    st.link_button(t("downloads.original_files"), settings.NCD_RISC_DOWNLOAD_URL, icon=":material/open_in_new:")

st.header(t("downloads.cite"), anchor=False)
layout.attribution()
st.write(t("downloads.cite.text"))
st.code(settings.NCD_RISC_CITATION, language=None, wrap_lines=True)
st.code(t("downloads.cite.dia", url=settings.GITHUB_URL), language=None, wrap_lines=True)

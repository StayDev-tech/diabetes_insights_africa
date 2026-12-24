"""About the Data: source, definitions, methods, coverage, limits and references."""
import pandas as pd
import streamlit as st

from dia import exports, settings
from dia.data.loader import load
from dia.i18n import language, t
from dia.i18n.countries import alphabetical
from dia.i18n.format import count, full_date
from dia.i18n.lookup import content
from dia.ui import components as ui
from dia.ui import layout

SECTIONS = ("sources", "definitions", "methods", "coverage", "limits", "reading", "differences", "project")


def coverage_table(reference):
    shown = pd.DataFrame({t("table.country"): reference[f"name_{language()}"], "ISO3": reference["iso3"],
                          t("table.subregion"): reference["m49_subregion_key"].map(lambda key: t(f"subregion.{key}")), "M49": reference["m49_subregion_code"],
                          t("about.coverage.estimates"): "1990\u20132022"})
    st.dataframe(shown.sort_values(t("table.country"), key=lambda names: names.map(alphabetical)), hide_index=True, height=400)


def quality(manifest):
    st.write(t("about.quality.text", n=count(len(manifest["checks"])), values=count(manifest["values_compared_with_raw"]),
               date=full_date(manifest["raw_files"][0]["download_date"])))
    st.code("\n".join(f"{file['name']}\nSHA-256: {file['sha256']}" for file in manifest["raw_files"]), language=None, wrap_lines=True)


data = load()
st.title(t("about.title"), anchor=False)
st.write(t("about.intro"))
layout.attribution()
for name in SECTIONS:
    with st.expander(t(f"about.{name}.title"), expanded=name == "sources"):
        with st.container(key=f"text_{name}"):
            if name == "project":
                st.code(settings.NCD_RISC_CITATION, language=None, wrap_lines=True)
            st.markdown(content(name, language()))
            if name == "coverage":
                coverage_table(data.reference)
            if name == "methods":
                st.markdown(f"**{t('about.quality.title')}**")
                quality(data.manifest)
st.download_button(t("downloads.documentation.button"), exports.documentation(data.manifest, language()).encode("utf-8-sig"), ui.file_name("documentation", ".txt"),
                   "text/plain", key="documentation", icon=":material/description:", on_click="ignore")

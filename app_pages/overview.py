"""Overview: what DIA is, and three ways in. The headline facts arrive with M3."""
import html

import streamlit as st

from dia import schema
from dia.i18n import direction, language, t
from dia.i18n.format import count, period
from dia.ui import layout

chips = [t("overview.chip.countries", n=count(schema.N_COUNTRIES)), period(schema.YEARS[0], schema.YEARS[-1]),
         t("overview.chip.sexes"), t("overview.chip.estimates")]
st.html(
    f'<div class="dia-hero" lang="{language()}" dir="{direction()}"><div>'
    f'<h1>{html.escape(t("overview.title"))}</h1><p>{html.escape(t("overview.intro"))}</p>'
    + "".join(f'<span class="dia-chip">{html.escape(chip)}</span>' for chip in chips)
    + f'</div><img src="{layout.logo_data_uri(660)}" alt="Diabetes Insights Africa"></div>'
)

ENTRY_POINTS = {"explore": "explore_africa", "trends": "trends_demographics", "downloads": "download_center"}
ICONS = {"explore": ":material/public:", "trends": ":material/show_chart:", "downloads": ":material/download:"}
for column, (section, file) in zip(st.columns(3, gap="medium"), ENTRY_POINTS.items(), strict=True):
    with column.container(key=f"card_{section}"):
        st.header(t(f"overview.entry.{section}.title"), anchor=False)
        st.write(t(f"overview.entry.{section}.text"))
        st.page_link(f"app_pages/{file}.py", label=t(f"overview.entry.{section}.link"), icon=ICONS[section])

st.header(t("overview.meaning.title"), anchor=False)
layout.note(t("overview.meaning.text"))

"""Overview: what DIA is, four headline facts, and three ways in."""
import html

import streamlit as st

from dia import methods, schema
from dia.data.loader import load
from dia.i18n import direction, language, t
from dia.i18n.countries import country_names
from dia.i18n.format import count, percent, period
from dia.ui import components as ui
from dia.ui import layout

chips = [t("overview.chip.countries", n=count(schema.N_COUNTRIES)), period(schema.YEARS[0], schema.YEARS[-1]),
         t("overview.chip.sexes"), t("overview.chip.estimates")]
st.html(
    f'<div class="dia-hero" lang="{language()}" dir="{direction()}"><div>'
    f'<h1>{html.escape(t("overview.title"))}</h1><p>{html.escape(t("overview.intro"))} {html.escape(t("common.disclaimer"))}</p>'
    + "".join(f'<span class="dia-chip">{html.escape(chip)}</span>' for chip in chips)
    + f'</div><img src="{layout.logo_data_uri(660)}" alt="Diabetes Insights Africa"></div>'
)

# Headline facts HF-1 to HF-4 (docs/page_specifications.md, 5.1): always age-standardised prevalence.
data, names = load(), country_names(load().reference)
FIRST, LAST = schema.YEARS[0], schema.YEARS[-1]
MEASURE = f'{t("estimate_type.age_standardised.name")}, {t("indicator.prevalence.ages")}'
facts = []
apart = {}
for sex in schema.SEXES:
    s = methods.summarise(methods.by_country(data.country, "prevalence", sex, LAST, "age_standardised"))
    facts.append((t("overview.fact.median", sex=t(f"common.sex.{sex}"), year=LAST), MEASURE, percent(s.median),
                  t("overview.fact.range", low=percent(s.lowest), low_country=names[s.lowest_country], high=percent(s.highest),
                    high_country=names[s.highest_country]), sex))
    risen, apart[sex] = methods.higher(data.country, "prevalence", sex, "age_standardised", FIRST, LAST)
    apart[sex] = {"risen": len(risen), "apart": len(apart[sex])}
facts.append((t("overview.fact.change", start=FIRST, end=LAST), MEASURE,
              t("overview.fact.change.value", women=apart["women"]["apart"], men=apart["men"]["apart"]), t("overview.fact.change.unit", n=schema.N_COUNTRIES, women_risen=apart["women"]["risen"], men_risen=apart["men"]["risen"]), None))
st.header(t("overview.facts.title"), anchor=False)
coverage = (t("overview.fact.coverage"), t("common.sex.each"), count(schema.N_COUNTRIES), period(FIRST, LAST), None)
ui.cards(*((*facts[:2], coverage, facts[2]) if layout.on_phone() else (coverage, *facts)))  # a phone shows the first two
with st.expander(t("overview.facts.method")):
    st.write(t("overview.facts.method.median"))
    st.write(t("overview.facts.method.change", start=FIRST, end=LAST, n=schema.N_COUNTRIES, women=apart["women"]["risen"], men=apart["men"]["risen"],
               women_apart=apart["women"]["apart"], men_apart=apart["men"]["apart"]))
    st.write(t("chart.source_line"))

ENTRY_POINTS = {"explore": "explore_africa", "trends": "trends_demographics", "downloads": "download_center"}
ICONS = {"explore": ":material/public:", "trends": ":material/show_chart:", "downloads": ":material/download:"}
for column, (section, file) in zip(st.columns(3, gap="medium"), ENTRY_POINTS.items(), strict=True):
    with column.container(key=f"card_{section}"):
        st.header(t(f"overview.entry.{section}.title"), anchor=False)
        st.write(t(f"overview.entry.{section}.text"))
        st.page_link(f"app_pages/{file}.py", label=t(f"overview.entry.{section}.link"), icon=ICONS[section])

st.header(t("overview.meaning.title"), anchor=False)
layout.note(t("overview.meaning.text"))

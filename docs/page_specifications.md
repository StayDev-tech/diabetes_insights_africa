# PAGE_SPECIFICATIONS.md — Diabetes Insights Africa (DIA)

| Field | Value |
|---|---|
| Document | 5 of 8 — Page Specifications |
| Version | 1.6 (v1.0 validated 21 Dec 2026; v1.1 = P-6 rationale updated after TECHNICAL_ARCHITECTURE.md TA-4, 21 Dec 2026; v1.2 = licence answer from NCD-RisC, v1.3 = indicator selector on the country profile, v1.4 = display choices of Trends & Demographics, 22 Dec 2026; v1.5 = format of the downloads, v1.6 = PDF country profile in one click, 24 Dec 2026) |
| Date | 2026-12-20 |
| Owner | Stay (project owner) |
| Status | **Validated by the project owner on 21 Dec 2026** |
| Depends on | PROJECT_REQUIREMENTS.md v1.0 (FR-…), DATA_DICTIONARY.md v1.0 (DD), METHODOLOGY.md v1.0 (METH), UX_UI_GUIDELINES.md v1.0 (UX) |

---

## 0. How to read this document

### 0.1 Purpose

This document defines **the information architecture of DIA and the behaviour of every section**: what each section is for, what it contains, how users interact with it, which data it needs and what it offers to download. It is the blueprint for the user interface.

It does not repeat visual rules (UX_UI_GUIDELINES.md), statistical rules (METHODOLOGY.md) or translation rules (I18N_GUIDELINES.md); it applies them and refers to them.

### 0.2 Labels

**[APPROVED]**, **[RECOMMENDATION]**, **[PENDING VERIFICATION]** (mainly Streamlit feasibility, to be confirmed in TECHNICAL_ARCHITECTURE.md), **[FUTURE]**.

### 0.3 Placeholders

Values that appear in layout sketches (e.g. "X%") are placeholders. **No figure in this document is a DIA result.** Every number in the application will come from the processed NCD-RisC data.

---

## 1. Information architecture

### 1.1 Principle [APPROVED]

A **small number of sections**, each with a clear purpose, and **fluid interactions inside each section**. Selecting a country, a year, an indicator or a sub-region updates the current section; it does not send the user to another page (FR-GEN-03).

### 1.2 Navigation hierarchy

```
DIA
├── A. Overview                      (entry point)
├── B. Explore Africa                (where? which country?)
│     ├── Map
│     ├── Country profile
│     ├── Compare countries
│     └── Sub-regions
├── C. Trends & Demographics         (how? over time, by sex, by age)
│     ├── Trends over time
│     ├── Women and men
│     └── Age groups
├── D. Download Center               (reuse)
└── E. About the Data                (trust and understanding)
      ├── Where do DIA's figures come from?
      ├── Indicators and definitions
      ├── Methodology
      ├── Geographic coverage
      ├── Limitations
      ├── How to read DIA's charts
      ├── Why figures differ from other sources
      └── References, citation and acknowledgements
```

- **Five sections** = five entries in the main navigation ([APPROVED] FR-GEN-01).
- **Sub-views** inside a section are switched with a segmented control (B, C) or expanders/tabs (E), never through the main navigation [APPROVED].
- **No additional section is proposed.** A glossary and a methodology page were considered as separate sections and rejected: both fit naturally in About the Data, and a sixth navigation entry would dilute the structure.

### 1.3 Division of roles between B and C [APPROVED]

Sections B and C both show countries and trends. To avoid duplication:

| | B. Explore Africa | C. Trends & Demographics |
|---|---|---|
| Central question | **Where** are estimates higher or lower? What is the situation of **this country**? | **How** have estimates changed, and how do they differ **by sex and age**? |
| Starting point | A place (map, country, sub-region) | A dimension (time, sex, age) |
| Trend content | A short summary trend inside the country profile | Detailed trends, changes between chosen years, comparisons |
| Typical user | "Show me Cameroon" | "How did prevalence change among women in Western Africa?" |

Each section links to the other with the current selection preserved (e.g. "See detailed trends for Cameroon").

---

## 2. Global elements (present on every section)

### 2.1 Header

| Element | Content / behaviour |
|---|---|
| Logo | Adapted DIA logo (UX §3.6); click → Overview |
| Main navigation | The five sections (UX §10.2: top bar, compact on small screens) |
| Language selector | FR / EN (V1.0); FR / EN / AR (V1.1); always visible, including on mobile |

Top navigation is available in Streamlit (`st.navigation` with `position="top"`, per the Streamlit documentation); its behaviour on mobile and in RTL is [PENDING VERIFICATION].

### 2.2 Context bar

Under each section title, a one-line summary of the active selections, e.g. *"Cameroon · Women · 2022 · Age-standardised · Prevalence (adults 18+)"*. It makes FR-GEN-05 visible at all times and lets users reset selections.

### 2.3 Footer

| Element | Content |
|---|---|
| Disclaimer | "DIA presents modelled population-level estimates. It does not diagnose diabetes or assess individual risk." (FR-GEN-08) |
| Short citation | "Source: NCD Risk Factor Collaboration (NCD-RisC), Lancet 2024. Processed by Diabetes Insights Africa." (METH §15.1) |
| Links | About the Data · Download Center · GitHub repository |
| Version | DIA version and data release (e.g. "DIA v1.0 · NCD-RisC 2024 estimates") |
| Map disclaimer | On sections with a map: boundary disclaimer (FR-EXP-08) |

### 2.4 Shared selection state [APPROVED]

These selections are shared across sections (FR-GEN-04):

| Selection | Shared? | Default |
|---|---|---|
| Language | Yes, always | Browser language if FR/EN, otherwise English (final rule in I18N_GUIDELINES.md) |
| Selected country | Yes | None (prompt to select) |
| Comparison list (≤ 5 countries) | Yes | Empty |
| Year | Yes | 2022 |
| Period (two years) | Yes | 1990–2022 |
| Indicator | Yes | Prevalence (18+) |
| Estimate type | Yes | Age-standardised |
| Sex (views showing one sex) | Yes | See decision P-1 |
| Sub-region | Yes | All Africa |

### 2.5 Shareable links [APPROVED — Could, FR-GEN-09]

If feasible, the URL reflects the section and main selections (e.g. `?section=explore&country=CMR&year=2022`), so that a profile can be shared. Feasibility in Streamlit (`st.query_params`) is [PENDING VERIFICATION]. If not done in V1.0, nothing else depends on it.

---

## 3. User journeys

| # | User | Goal | Journey |
|---|---|---|---|
| J-1 | Master's student (French) | Cite Cameroon's estimate in a thesis | Overview → "Explore a country" → types "Cameroun" → Country profile (women and men, 2022, intervals) → "Download this country's data" (CSV + metadata with citation) |
| J-2 | Journalist | Compare five West African countries | Explore Africa → Compare countries → selects 5 countries → dot plot 2022 → switches sex → downloads the chart (PNG with source) |
| J-3 | Public-health professional | Understand changes since 1990 in Eastern Africa | Trends & Demographics → Trends over time → scope "Eastern Africa" → median of country estimates per year + all countries → change 1990–2022 table |
| J-4 | Researcher | Obtain the processed African dataset | Download Center → global dataset + data dictionary + metadata (or link to NCD-RisC, depending on FR-DATA-07) |
| J-5 | Member of the public | Understand what the numbers mean | Overview → headline facts → "What do these figures mean?" → About the Data (plain-language text, METH §2.2) |
| J-6 | Map-first user | See geographic patterns and click a country | Explore Africa → Map (women, 2022) → clicks Kenya → Country profile opens in the same section, selections kept |

---

## 4. Standard specification template

Each section below is specified with the same twelve items required by the project brief:

1. Purpose · 2. Target users · 3. Main content · 4. Layout · 5. Components · 6. Interactions · 7. Navigation behaviour · 8. Data requirements · 9. Empty and error states · 10. Responsive behaviour · 11. Multilingual requirements · 12. Download options

---

## 5. Section A — Overview

| Item | Specification |
|---|---|
| 1. Purpose | Welcome users, explain in a few seconds what DIA is and is not, show a few essential facts, and lead them into the platform. **Not a dashboard** |
| 2. Target users | All, especially first-time visitors and the general public |
| 3. Main content | (a) Hero: title, tagline (provisional; omitted until approved), 2–3 sentence introduction, disclaimer line. (b) Headline facts (≤ 4, see §5.1). (c) Three entry points: "Explore a country", "See trends over time", "Download data". (d) A short "What do these figures mean?" block linking to About the Data |
| 4. Layout | Desktop: hero full width → row of headline-fact cards → row of three entry-point cards → "What do these figures mean?" block. Generous whitespace; no chart in V1.0 except, optionally, a small static map preview (decision P-3) |
| 5. Components | KPI cards (UX §9.2), entry-point cards (icon, title, one sentence, link), callout card |
| 6. Interactions | Entry-point cards navigate to the corresponding section (this is a real navigation, not a minor interaction). Headline-fact cards: info popover with definition and source |
| 7. Navigation behaviour | Default landing section. "Explore a country" opens B with the country selector focused |
| 8. Data requirements | `country_estimates` (2022 and 1990, age-standardised prevalence, both sexes); reference table (54 countries) |
| 9. Empty / error states | Data loading error → error card (UX §15), entry points still visible |
| 10. Responsive | Mobile: hero → 2 headline facts (others under "More figures") → entry points stacked |
| 11. Multilingual | All text from translation keys; numbers formatted per language |
| 12. Downloads | None on this section (links to Download Center) |

### 5.1 Headline facts [APPROVED 21 Dec 2026 — decision P-2]

Each fact is computed from the data, states sex, year, indicator and estimate type, and follows METHODOLOGY.md (no regional or African "prevalence", no combined sexes).

| # | Fact | Method |
|---|---|---|
| HF-1 | "54 African states · 1990–2022 · women and men" | Coverage (DD §6.2) |
| HF-2 | Women, 2022: median of the 54 country estimates (age-standardised prevalence, 18+), with the lowest and highest country | METH §9.5 (S-3) |
| HF-3 | Men, 2022: same | METH §9.5 (S-3) |
| HF-4 | Number of countries where the estimated prevalence (age-standardised, 18+) was higher in 2022 than in 1990 **and the two 95% uncertainty intervals do not overlap**, for women and for men, out of 54. Worded factually (e.g. "In N of 54 countries, the 2022 estimate for women is higher than the 1990 estimate and their uncertainty intervals do not overlap"), with no statistical conclusion | METH §7.1 (S-4) and §7.5 |

Each card's label explicitly says "median of country estimates", never "prevalence in Africa".

---

## 6. Section B — Explore Africa

### 6.1 Section-level specification

| Item | Specification |
|---|---|
| 1. Purpose | Central exploration space: geographic overview, country profiles, country comparisons and sub-regional comparisons in one workflow |
| 2. Target users | All; especially students, journalists and public-health professionals |
| 3. Main content | Four sub-views: **Map · Country profile · Compare countries · Sub-regions** |
| 4. Layout | Section title (question form: "Where are estimates higher or lower?") → context bar → segmented control for the sub-view → filters row → sub-view content |
| 5. Components | Segmented control (sub-views), filters (UX §12), map, list/table, KPI cards, charts, callouts, download buttons |
| 6. Interactions | Switching sub-view keeps selections. Selecting a country anywhere (map click, list row, search box) opens **Country profile** within B |
| 7. Navigation behaviour | Stays in B for all minor interactions. Cross-links to C ("See detailed trends") keep the selection |
| 8. Data requirements | `country_estimates`, `age_specific_estimates` (profile only), reference table, map geometry (source in TECHNICAL_ARCHITECTURE.md), data-availability flag list (after PV-7) |
| 9. Empty / error states | Per sub-view below |
| 10. Responsive | Per sub-view below; segmented control scrolls horizontally on mobile if needed |
| 11. Multilingual | Country names from the reference table in the active language; search accepts names in the active language and ISO3 codes |
| 12. Downloads | Contextual: data of the current view (CSV + metadata) and each chart (PNG); PDF country profile (Should) |

Sub-views use a segmented control rather than tabs [APPROVED P-6; confirmed by TECHNICAL_ARCHITECTURE.md TA-4, 21 Dec 2026]. *Update v1.1:* the original performance argument no longer separates the two options, because recent Streamlit versions can also run only the selected tab (TECHNICAL_ARCHITECTURE.md CV-3). The segmented control is kept because it is compact, works well on mobile, cannot be deselected by accident (`required`), and was already approved; only the visible sub-view's code runs.

### 6.2 Sub-view B1 — Map

| Item | Specification |
|---|---|
| Purpose | Show geographic patterns of one indicator for one sex and one year |
| Content | Choropleth of the 54 states (UX §14) + **accessible companion list** with the same essential information (country, sub-region, value, interval, flag) ([APPROVED] U-10) |
| Filters | Indicator (Prevalence 18+ / Treated 30+) · Estimate type · **Sex: Women / Men** ([APPROVED] FR-EXP-01) · Year (slider 1990–2022) |
| Layout | Desktop: map (2/3) + list (1/3). Tablet: map then list. Mobile: list first, map below (UX §17) |
| Interactions | Hover/tap tooltip (country, value, interval, sex, year, type). Click/tap a country → Country profile. List row click → Country profile. Changing the year keeps the colour thresholds fixed (UX §14.2) |
| Feasibility | Clicking a country on a Plotly choropleth and receiving it in Streamlit is reported to work with `on_select` [PENDING VERIFICATION by prototype]. Fallback: the list and the search box always allow selection |
| Notes | Legend with unit and thresholds; Western Sahara in hatched neutral grey; small island states as circles; data-availability flag (after PV-7); boundary disclaimer |
| Empty / error | Map fails to render → list remains usable, with a message "The map could not be displayed; use the list below" |
| Downloads | Map PNG (title, legend, source, disclaimer embedded); CSV of the 54 values shown |

### 6.3 Sub-view B2 — Country profile

| Item | Specification |
|---|---|
| Purpose | Everything essential about one country, on one screen |
| Entry | Search box (always visible at the top of B2), map click, list click, link from another section |
| Content (in order) | (1) Header: country name, M49 sub-region, data-availability note if applicable (callout). (2) **Four KPI cards**: prevalence women, prevalence men (age-standardised, 18+, 2022, with intervals); treated women, treated men (age-standardised, 30+, 2022, with intervals). (3) Trend chart 1990–2022, women and men, with interval bands (summary). (4) Change 1990 → 2022 in percentage points for women and men, worded per METH §7.5. (5) Expander "Crude vs age-standardised": both values for 2022 with explanation (METH §12.1). (6) Sub-region context: dot strip of the sub-region with this country highlighted and the median line. (7) Links: "Compare with other countries" (adds to comparison list), "See detailed trends and age groups" (→ C) |
| Filters | Year (default 2022) for KPI cards; estimate type toggle (default age-standardised); indicator selector (prevalence or treated) for the trend, the change sentences and the sub-region context, placed just above them (v1.3, approved 22 Dec 2026). Sex is **not** a filter here: women and men are always both shown, side by side |
| Limits | 4 KPI cards, 1 primary chart + 2 secondary (UX §2.1) |
| Empty state | No country selected: "Select a country to see its profile" + search box + 3 suggestion chips |
| Error state | Data for the country not found (should not happen): error card; other countries remain selectable |
| Responsive | Mobile: header → 2 KPI cards (prevalence) → trend → "More figures" (treatment) → expanders |
| Downloads | Country CSV (all years, both sexes, both estimate types, both indicators, with metadata); trend chart PNG; **PDF country profile** in FR/EN ([APPROVED] Should, FR-DL-07) |

### 6.4 Sub-view B3 — Compare countries

| Item | Specification |
|---|---|
| Purpose | Compare up to 5 countries ([APPROVED] FR-EXP-04) |
| Selection | Multiselect with search, maximum 5; countries added from profiles appear here; "Clear" button |
| Content | (1) **Dot plot** for the selected year: one row per country, women ● and men ◆ with interval whiskers, sorted by the selected sex's estimate (UX §13.1, U-5). (2) Short automatic sentence describing the highest and lowest estimates with the interval wording of METH §7.5. (3) Trends: **small multiples** (one panel per country, same scales) by default; option "Overlay countries" (one sex at a time, country palette UX §13.3) |
| Filters | Indicator · Estimate type · Year · (overlay only) Sex |
| Empty state | Fewer than 2 countries: "Select at least 2 countries to compare (up to 5)" |
| Limit state | 6th country: "You can compare up to 5 countries. Remove one to add another." |
| Responsive | Mobile: dot plot full width with country names shortened if needed; small multiples one per row |
| Downloads | CSV of the selected countries (all years); dot plot PNG; trends PNG |

### 6.5 Sub-view B4 — Sub-regions

| Item | Specification |
|---|---|
| Purpose | Compare the five M49 sub-regions ([APPROVED] D-2) using the approved distribution method ([APPROVED] D-3) |
| Content | (1) **Dot strip**: one dot per country with its interval, grouped by sub-region, median as a short navy line labelled "Median of country estimates" (UX §13.3, METH §9.3). Women and men in two panels side by side (never pooled). (2) Summary table: sub-region, n countries, median, minimum (country), maximum (country), for women and men. (3) Method note: "Each country counts equally. This is not a population-weighted regional prevalence." and "No uncertainty interval can be computed for these summaries." (METH §9.4, §9.6) |
| Filters | Indicator · Estimate type · Year |
| Interactions | Click a dot → Country profile (B2). Selecting a sub-region highlights its countries |
| Responsive | Mobile: one sex panel at a time with a Women / Men toggle; table scrolls horizontally |
| Downloads | Summary table CSV (with method note in metadata); dot strip PNG |

---

## 7. Section C — Trends & Demographics

### 7.1 Section-level specification

| Item | Specification |
|---|---|
| 1. Purpose | Explore change over time and differences between women and men and across age groups |
| 2. Target users | Public-health professionals, researchers, students |
| 3. Main content | Three sub-views: **Trends over time · Women and men · Age groups** |
| 4. Layout | Section title ("How have estimates changed, and how do they differ by sex and age?") → context bar → segmented control → filters → content |
| 5. Components | Segmented control, filters, line charts with bands, dumbbell/dot charts, tables, callouts, downloads |
| 6. Interactions | All updates in place; country and period selections shared with B |
| 7. Navigation behaviour | Cross-link "See this country's profile" → B2 |
| 8. Data requirements | `country_estimates`, `age_specific_estimates`, reference table |
| 9. Empty / error states | Per sub-view |
| 10. Responsive | Charts full width on mobile; tables scroll |
| 11. Multilingual | Chart titles, axes, legends and automatic sentences from translation keys; age-group labels localised ("85+") |
| 12. Downloads | Contextual CSV and PNG for each chart |

### 7.2 Sub-view C1 — Trends over time

| Item | Specification |
|---|---|
| Scope selector | One country · up to 5 countries · one sub-region · all Africa |
| Content — country | Line chart 1990–2022, women and men, interval bands (age-standardised by default) |
| Content — several countries | Small multiples (as B3) |
| Content — sub-region or Africa | All countries as thin slate lines + **median of country estimates per year** as a navy line, one panel per sex (decision P-4). Labelled "Median of country estimates (each country counts equally)". The interval bands of the countries are not drawn, because up to 54 bands would be unreadable; the intervals of the two chosen years are in the change table, and the reading guide says so (v1.4, approved 22 Dec 2026) |
| Change table | For the selected scope and period (default 1990–2022): value at start, value at end (with intervals), change in percentage points, and the interval sentence of METH §7.5. No relative change ([APPROVED] METH §7.2) |
| Notes | Callout: "Estimates come from a smoothed model; small year-to-year changes should not be interpreted" (METH §10.2 T-4). No projection after 2022. With crude estimates and more than one country, a note says that crude values should not be compared between countries; the same note is shown in B3 and C2 (v1.4, approved 22 Dec 2026) |
| Filters | Indicator · Estimate type · Period (two-handle slider) |
| Empty state | No scope selected: default to "All Africa" so the view is never empty |
| Downloads | CSV of the series shown; chart PNG; change table CSV |

### 7.3 Sub-view C2 — Women and men

| Item | Specification |
|---|---|
| Purpose | Show how estimates differ between women and men |
| Content | (1) **Dumbbell chart** for the selected year: one row per country, women ● and men ◆ joined by a thin line, sorted by the difference (decision P-5). Up to 54 rows, filterable by sub-region. (2) Difference women − men in percentage points in the tooltip and table, with METH §7.5 wording. (3) Note: "Women and men are always shown separately; DIA does not compute a combined value" (FR-GEN-10) |
| Filters | Indicator · Estimate type · Year · Sub-region |
| Wording rule | "Estimated prevalence was higher among women than among men", never "women are at higher risk" (METH §11.1) |
| Responsive | Mobile: filtered to one sub-region by default to keep the chart readable; country names are written above the rows so that the points use the full width (v1.4, approved 22 Dec 2026) |
| Downloads | CSV (country, women, men, intervals, difference); chart PNG |

### 7.4 Sub-view C3 — Age groups

| Item | Specification |
|---|---|
| Purpose | Show how estimates vary across the 15 age groups |
| Content | Line/dot chart by age group (ordered 18–19 … 85+), women and men, with intervals, for one country and one year. Treatment shown from 30–34 only, with the note "Treatment is estimated only for people aged 30 and over" (DD §11, METH §11.2). Optional: compare two years for the same country |
| Filters | Country (required) · Indicator · Year |
| Notes | Age-specific values are neither crude nor age-standardised; the estimate-type filter is hidden here (UX §12.2 rule 3). Unequal group widths noted (18–19, 85+) |
| Empty state | No country: "Select a country to see estimates by age group" |
| Downloads | CSV of the age profile; chart PNG |

---

## 8. Section D — Download Center

| Item | Specification |
|---|---|
| 1. Purpose | Central place to obtain DIA's data and documentation for reuse, with context preserved ([APPROVED] SO-4, FR-DL-01…08) |
| 2. Target users | Researchers, students, journalists |
| 3. Main content | (1) **Global datasets**: `country_estimates` (54 countries, 1990–2022, both sexes, crude and age-standardised, both indicators); `age_specific_estimates`; `countries_africa` reference table. (2) **Documentation**: metadata file (source, citation, definitions, units, period, download date, DIA version, limitations, missing-value conventions); data dictionary summary. (3) **PDF country profile**: country selector + "Generate PDF" (Should). (4) **Original source**: link to the NCD-RisC download page and paper (FR-DL-08). (5) "How to cite DIA and NCD-RisC" box |
| 4. Layout | Introduction (2 sentences) → cards for each download (title, description, format, size, row count, "Download") → citation box → note on contextual downloads |
| 5. Components | Download cards, download buttons, country selector (PDF), callouts |
| 6. Interactions | One click per download. For the PDF country profile, the file is prepared after the click and the download starts by itself, a few seconds later (v1.6: one click instead of two) |
| 7. Navigation behaviour | Stays in D |
| 8. Data requirements | Processed tables, reference table, metadata, PDF template |
| 9. Empty / error states | File generation error → error card with link to the original NCD-RisC data |
| 10. Responsive | Cards stacked on mobile |
| 11. Multilingual | Card texts translated; dataset content language follows the policy of I18N_GUIDELINES.md (FR-DL-06) |
| 12. Downloads | This *is* the downloads section |

### 8.1 Global vs contextual downloads

| Type | Where | Content |
|---|---|---|
| **Global** | Download Center only | Complete processed datasets, reference table, metadata, documentation |
| **Contextual** | Next to each chart/table in B and C (and listed as an explanation in D) | Exactly the data and chart the user is looking at, with the current filters, plus metadata |
| **PDF country profile** | Country profile (B2) and Download Center | Country profile in FR or EN (V1.0), AR (V1.1) |

### 8.2 Licence condition [APPROVED — FR-DATA-07]

**Update 22 Dec 2026:** NCD-RisC confirmed this right (PV-6) for academic, non-commercial use only. Data downloads are therefore allowed. The Download Center shows the required attribution statement and the non-commercial notice next to the data (DATA_DICTIONARY.md §1.2).

The rules below applied before the confirmation and remain the behaviour when the switch is off:

- the global dataset cards are replaced by a card linking to the original NCD-RisC files, and
- contextual CSV downloads are also suspended (they redistribute data too); chart PNG downloads remain available, since a chart is a visualisation with full attribution [APPROVED P-7 — to confirm with the licence answer].

The interface must handle both states with a single configuration switch, so no redesign is needed when the answer arrives.

### 8.3 What every data download contains [APPROVED — FR-DL-03]

A CSV file plus a metadata file (or a header block) with: source and full citation · the NCD-RisC attribution statement, word for word · the non-commercial notice · indicator definitions and age ranges · estimate type · units (proportions 0–1 in the CSV, or percentages, per I18N/Doc 7 decision) · period · DIA version · download date · missing-value conventions · key limitations · the sex-separation note.

**Format chosen (v1.5, approved 24 Dec 2026):**

- Each data download is **one ZIP file** with the table (`.csv`) and its explanations (`_metadata.txt`, in the active language), so that a table is not separated from its source.
- Every row of the NCD-RisC estimates also has a `source` column with a short source and the non-commercial notice, in case the two files are separated.
- Estimates are percentages with at most 4 decimals (`_pct` columns, I18N §13).
- Images are always on a white background, also in dark mode, and contain the exact NCD-RisC attribution statement.
- File names carry the date on which the NCD-RisC files were downloaded, not the date of the click.

---

## 9. Section E — About the Data

| Item | Specification |
|---|---|
| 1. Purpose | Build trust and understanding: sources, definitions, methods, coverage, limitations, references ([APPROVED] FR-ABT-01…06) |
| 2. Target users | All; especially researchers and anyone checking reliability |
| 3. Main content | Eight sub-sections (see §1.2), in expanders or anchored blocks: (1) "Where do DIA's figures come from?" (approved text, METH §2.2). (2) Indicators and definitions (DD §9), with "Treated: 30% means 30% of people with diabetes aged 30+". (3) Methodology summary (what DIA does and does not calculate; METH §7, §9). (4) Geographic coverage: table of the 54 states, sub-region, data-availability flag; note on Western Sahara and territories (DD §6). (5) Limitations (DD §15, METH §13.2). (6) How to read DIA's charts (intervals, crude vs age-standardised, medians). (7) Why figures differ from other sources (METH §12.4). (8) References, citation, acknowledgements, about the project and its author |
| 4. Layout | Short introduction → table of contents → expanders. Long text limited to readable line length (UX §5.3) |
| 5. Components | Expanders, tables, callouts, links |
| 6. Interactions | Expand/collapse; anchors reachable from "Learn more" links elsewhere in DIA |
| 7. Navigation behaviour | Other sections link to specific sub-sections (e.g. info icon on "age-standardised" → definition) |
| 8. Data requirements | Reference table (coverage), data-availability list (PV-7), static texts |
| 9. Empty / error states | Static content; no data dependency except the coverage table |
| 10. Responsive | Single column; tables scroll horizontally |
| 11. Multilingual | Long texts translated by the reviewers; scientific terms from the glossary of I18N_GUIDELINES.md |
| 12. Downloads | Metadata / methodology summary as a text file; links to the paper and appendix |

---

## 10. Relationships between sections

| From → To | Link | Selection kept |
|---|---|---|
| Overview → B | "Explore a country" | — (focus on search) |
| Overview → C | "See trends over time" | — |
| Overview → D | "Download data" | — |
| Overview → E | "What do these figures mean?" | — |
| B2 → C1 / C3 | "See detailed trends / age groups" | Country, year |
| B2 → B3 | "Compare with other countries" | Country added to comparison list |
| C → B2 | "See this country's profile" | Country |
| Any chart → E | "How to read this chart" / info icons | — |
| Any chart → contextual download | Download buttons | Current filters |

---

## 11. Traceability: requirements → sections

| Requirement (Document 1) | Section(s) |
|---|---|
| FR-GEN-01…08 | All (global elements §2) |
| FR-GEN-09 shareable link | §2.5 (Could) |
| FR-GEN-10/11 sex separation | All; especially B1, B2, B4, C2 |
| FR-IND-01…06 | B, C, E |
| FR-OVR-01…04 | A |
| FR-EXP-01 map with sex selector | B1 |
| FR-EXP-02/03 country profile | B2 |
| FR-EXP-04 compare ≤ 5 | B3 |
| FR-EXP-05/06 sub-regions | B4, C1 |
| FR-EXP-07 rankings with intervals | B1 list, B3 |
| FR-EXP-08 map disclaimer | B1, footer |
| FR-TRD-01…05 | C1, C2, C3 |
| FR-DL-01…08 | D, contextual downloads in B and C |
| FR-ABT-01…06 | E |
| FR-I18N-01…07 | All (I18N_GUIDELINES.md) |

---

## 12. Decisions (all approved 21 Dec 2026)

| ID | Question | Recommendation |
|---|---|---|
| P-1 | Default sex in views that show one sex at a time (map, overlays) | **[APPROVED 21 Dec 2026]** **Women** by default, fixed and documented, with the Women / Men selector always prominent. There is no scientific reason to prefer one; a fixed default avoids random behaviour. Alternative: men, or remember the user's last choice only |
| P-2 | Headline facts of the Overview | **[APPROVED 21 Dec 2026]** HF-1 to HF-4 (§5.1), with HF-4 based on non-overlapping intervals |
| P-3 | Small static map preview on the Overview | **[APPROVED 21 Dec 2026, provisional]** No map in the initial V1.0 design; the decision will be reviewed on the final rendering of the Overview |
| P-4 | Sub-region and Africa trends shown as "median of country estimates per year" plus all country lines | Yes (applies the approved method S-3 year by year) |
| P-5 | Dumbbell chart for women vs men | Yes |
| P-6 | Sub-views switched with a segmented control rather than tabs | Yes; confirmed 21 Dec 2026 (TA-4), reason updated in §6.1 (v1.1) |
| P-7 | During the licence wait, suspend contextual CSV downloads but keep chart PNGs | Yes, until NCD-RisC answers |
| P-8 | Division of roles between B (place) and C (dimension) | As in §1.3 |

---

*End of PAGE_SPECIFICATIONS.md v1.6 — v1.0 validated 21 Dec 2026; v1.1 minor update from TECHNICAL_ARCHITECTURE.md; v1.2 licence answer and v1.3 indicator selector and v1.4 display choices of Trends & Demographics, 22 Dec 2026; v1.5 format of the downloads and v1.6 PDF country profile in one click, 24 Dec 2026.*

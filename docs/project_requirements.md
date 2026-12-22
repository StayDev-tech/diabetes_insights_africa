# PROJECT_REQUIREMENTS.md — Diabetes Insights Africa (DIA)

| Field | Value |
|---|---|
| Document | 1 of 8 — Project Requirements |
| Version | 1.1 (v1.0 validated 18 Dec 2026; v1.1 = licence answer from NCD-RisC, 22 Dec 2026) |
| Date | 2026-12-18 |
| Owner | Stay (project owner) |
| Status | **Validated by the project owner on 18 Dec 2026** |
| Next documents | DATA_DICTIONARY.md → METHODOLOGY.md → UX_UI_GUIDELINES.md → PAGE_SPECIFICATIONS.md → I18N_GUIDELINES.md → TECHNICAL_ARCHITECTURE.md → ACCEPTANCE_CRITERIA.md |

---

## 0. How to read this document

### 0.1 Purpose

This document defines **what DIA is, why it exists, whom it serves and what its first version (V1) must deliver**. It is the reference against which the seven other documents are checked. It describes *what* is required, not *how* it will be built: implementation choices belong to TECHNICAL_ARCHITECTURE.md, statistical choices to METHODOLOGY.md.

### 0.2 Status labels

Every important statement carries one of these labels, so that proposals are never confused with decisions.

| Label | Meaning |
|---|---|
| **[APPROVED]** | Decided by the project owner. Changing it requires explicit approval. |
| **[RECOMMENDATION]** | Proposed in this document. Not binding until approved. |
| **[ASSUMPTION]** | Treated as true for planning, but not formally confirmed. |
| **[PENDING VERIFICATION]** | Depends on facts not yet checked (usually in the datasets). |
| **[DECISION NEEDED]** | Cannot be settled without the project owner. Listed in §14. |
| **[FUTURE]** | Explicitly outside V1. |

### 0.3 Priority scale (MoSCoW)

| Priority | Meaning for V1 |
|---|---|
| **Must** | V1 is not releasable without it. |
| **Should** | Important; included unless time runs out, and its absence must be documented. |
| **Could** | Desirable improvement, done only if Must and Should items are complete. |
| **Won't (V1)** | Deliberately excluded from V1; may return later. |

### 0.4 Requirement identifiers

Requirements are numbered so that PAGE_SPECIFICATIONS.md and ACCEPTANCE_CRITERIA.md can reference them: `FR-` (functional), `NFR-` (non-functional), `C-` (constraint), `A-` (assumption), `D-` (open decision), `SC-` (success criterion).

---

## 1. Project identity and overview

| Element | Value | Status |
|---|---|---|
| Full name | Diabetes Insights Africa | [APPROVED] |
| Abbreviation | DIA | [APPROVED] |
| Working description | "A Data Science exploration of diabetes trends across African populations." | [APPROVED] (may be refined) |
| Tagline | "Data. Better Insights. Healthier Africa." | Provisional — not yet approved |
| Logo | `images/branding/dia_logo.png` (preliminary concept, currently navy, red and gold) | [APPROVED] 18 Dec 2026: the logo will be adapted to the approved interface palette; details in UX_UI_GUIDELINES.md |
| Domain | Data Science, healthcare analytics, epidemiology, public health | [APPROVED] |
| Geographical focus | The 54 African states of the United Nations African States grouping, North Africa included | [APPROVED] (decision of 18 Dec 2026) |
| Primary data source | NCD Risk Factor Collaboration (NCD-RisC), 2024 diabetes estimates, 1990–2022 | [APPROVED] |
| Product form | Public, read-only, multipage interactive web dashboard | [APPROVED] |
| Dashboard framework | Streamlit (Python) | [APPROVED] as intended framework; capabilities to be verified in TECHNICAL_ARCHITECTURE.md |
| Interface languages | French, English, Arabic (with right-to-left layout) | [APPROVED] as a core requirement. Delivery in two steps (D-1, approved 18 Dec 2026): FR and EN in V1.0, Arabic content and RTL finalised in V1.1 |
| Project language | English for code, documentation, repository and deliverables | [APPROVED] |
| Project type | Student-led portfolio project, developed by one person | [APPROVED] |

### 1.1 Overview

DIA turns published, population-level diabetes estimates for African countries into an interactive platform where users can see how estimated diabetes prevalence and treatment coverage vary **between countries, between sub-regions, between women and men, across age groups and over time (1990–2022)**, and can download the underlying data and charts with their context preserved.

DIA does not produce new epidemiological estimates. It **selects, organises, explains and visualises** estimates produced and published by NCD-RisC, and documents every transformation it applies.

---

## 2. Problem statement

### 2.1 The problem

Population-level diabetes estimates for African countries already exist. NCD-RisC publishes modelled estimates for 200 countries and territories, for every year from 1990 to 2022, with uncertainty intervals ([NCD-RisC, *Lancet* 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC7616842)). However, for most people these estimates are hard to use:

1. **Format barrier.** The estimates are distributed as large CSV files covering the whole world (13,200 rows per country file, verified locally), with technical column names. Exploring them requires programming or spreadsheet skills.
2. **Comprehension barrier.** Concepts such as *age-standardised* versus *crude* prevalence, *95% credible intervals* or *modelled estimates* are not intuitive for non-specialists, and are easily misinterpreted.
3. **Comparison barrier.** Comparing countries, sub-regions, sexes or periods requires filtering, reshaping and charting the data manually.
4. **Context barrier.** When figures are copied into reports or presentations, their source, definition, age range and uncertainty are often lost.
5. **Language barrier.** Much of the African continent works primarily in French or Arabic, while most epidemiological resources are published in English.

### 2.2 What DIA does about it

DIA addresses an **accessibility and comprehension** problem, not a clinical one. It offers a structured, explained, multilingual way to explore existing estimates and to reuse them correctly.

### 2.3 What DIA does not claim

DIA must never claim, in the interface, the README or any communication, that it:

- diagnoses diabetes or assesses any individual's risk;
- predicts future prevalence (V1 shows 1990–2022 only);
- explains *why* prevalence differs between countries (descriptive comparisons are not causal evidence);
- directly reduces diabetes prevalence or improves health outcomes;
- replaces professional medical advice, official national statistics or the original NCD-RisC publication.

> **[RECOMMENDATION]** The provisional tagline "Healthier Africa" expresses an aspiration, not a claim, which is acceptable. When the tagline is finalised, avoid any wording that suggests DIA itself produces health outcomes.

---

## 3. Vision and mission

**[RECOMMENDATION]** — proposed wording, to be validated.

**Vision.** Population-level diabetes information about Africa should be easy to find, understand, compare and reuse, for specialists and non-specialists alike, in French, English and Arabic.

**Mission.** DIA turns peer-reviewed, modelled diabetes estimates for the 54 African states into a transparent, multilingual and interactive exploration platform. It explains what the estimates mean and what they cannot show, and it lets users download data and charts with their sources and limitations attached.

---

## 4. Objectives

### 4.1 Main objective [APPROVED]

Make population-level diabetes estimates across Africa more accessible, understandable and explorable through data science, descriptive statistics and interactive visualisation.

### 4.2 Secondary objectives

| ID | Objective | Status |
|---|---|---|
| SO-1 | Answer the project's research questions **to the extent the data allow** (see §4.3). | [APPROVED] |
| SO-2 | Document transparently the actual coverage of the 54 states in the datasets, including missing countries. | [APPROVED] |
| SO-3 | Explain key epidemiological concepts (modelled estimate, crude vs age-standardised, uncertainty interval) in plain language. | [APPROVED] |
| SO-4 | Allow users to download data and charts that keep their source, definitions, period, units and limitations. | [APPROVED] |
| SO-5 | Provide a complete, equivalent experience in French, English and Arabic. | [APPROVED] — FR/EN in V1.0, AR in V1.1 (D-1) |
| SO-6 | Produce a reproducible, well-documented portfolio project on GitHub. | [APPROVED] |
| SO-7 | Develop the project owner's data science skills: the owner must be able to explain every analytical decision. | [APPROVED] |

### 4.3 Research questions and current feasibility

These are questions, not predetermined conclusions. Feasibility is assessed from what has been verified so far.

| # | Research question | Data that would answer it | Feasibility today |
|---|---|---|---|
| RQ-1 | How has estimated diabetes prevalence evolved in African countries from 1990 to 2022? | Country CSVs, all years | Feasible. Year column verified; exact year range [PENDING VERIFICATION]. |
| RQ-2 | Which countries have the highest and lowest estimated prevalence? | Age-standardised CSV | Feasible, **with uncertainty**: rankings must show intervals, because overlapping intervals mean two countries cannot be reliably distinguished. |
| RQ-3 | How do estimates differ between women and men? | Sex column | Feasible. Sex values [PENDING VERIFICATION] (see note below). |
| RQ-4 | How do estimates vary across age groups? | Age-specific file (ZIP) | Plausible but **not yet verified**: the ZIP has not been opened; age bands unknown. |
| RQ-5 | What geographical patterns can be observed? | Country CSVs + sub-region classification + map geometry | Feasible for country-level maps. Sub-regional *aggregates* depend on D-3. |
| RQ-6 | How do crude and age-standardised estimates differ? | Both CSVs | Feasible. Both files share the same 11 columns (verified locally). |
| RQ-7 | Which other diabetes indicators can be explored? | All files | Verified so far: **prevalence of diabetes (age 18+)** and **proportion of people with diabetes who were treated (age 30+)**, each with lower and upper 95% bounds. Indicators of diagnosis or control are **not** present in the files inspected. |

> **Note on sex categories [PENDING VERIFICATION].** Each country CSV has 13,200 rows. NCD-RisC reports 200 countries and territories, separately for women and men. 200 countries × 2 sexes × 33 years (1990–2022) = 13,200, which strongly suggests that **no "both sexes" estimate is provided**. If confirmed, DIA cannot display a single combined national figure without additional population data. This has consequences for the Overview, maps and rankings, and is discussed in D-3.

---

## 5. Target users and their needs

### 5.1 User groups

**[RECOMMENDATION]** Distinguish *primary* users (whose needs drive design decisions when they conflict) from *secondary* users (served as well as possible). Designing equally for six audiences in nine days risks serving none of them well.

| User group | Priority | Main needs | What DIA offers | What DIA does not offer |
|---|---|---|---|---|
| University students and academics | Primary | Reliable figures for coursework and theses; correct citation; understanding of methods | Explained indicators, downloadable CSV and charts with citation, methodology page | Raw survey data, statistical modelling tools |
| Public health professionals | Primary | Quick country and sub-regional comparisons; trends; sex differences; uncertainty | Country profiles, comparisons, trends, intervals | Sub-national data, health-system data, programme evaluation |
| Journalists and data enthusiasts | Primary | Clear, quotable, correctly qualified figures; ready-to-use charts | Plain-language explanations, chart downloads with source embedded, interpretation guidance | Causal explanations, rankings presented without uncertainty |
| Researchers and epidemiologists | Secondary | Fast access to the African subset; traceability to the original source | Filtered downloads, links to the original NCD-RisC files and paper | A replacement for the original dataset or paper |
| Health institutions and policymakers | Secondary | High-level situation overview by country and sub-region | Overview and country profiles with caveats | Policy recommendations, forecasts, cost data |
| General public interested in diabetes in Africa | Secondary | Simple, trustworthy explanations in their language | Overview, plain-language texts, three languages | Personal medical information or advice |

### 5.2 Cross-cutting user needs

| ID | Need |
|---|---|
| UN-1 | Understand within a few seconds what a page shows and what the main message is. |
| UN-2 | Know at all times *which* indicator, sex, age range, year and estimate type (crude / age-standardised) is displayed. |
| UN-3 | See uncertainty without needing statistical training. |
| UN-4 | Find a country quickly (search, map, list). |
| UN-5 | Use the platform in French, English or Arabic, with the same content quality. |
| UN-6 | Reuse data and charts without losing context. |
| UN-7 | Know immediately when a value is missing, and why where known. |
| UN-8 | Use the platform on a phone as well as on a computer. |

---

## 6. Expected value and contribution

| Contribution | How DIA delivers it | Limit to state honestly |
|---|---|---|
| Access to epidemiological information | African subset of NCD-RisC presented interactively, in three languages | DIA republishes existing estimates; it adds no new data. |
| Understanding | Plain-language explanations next to every indicator and chart | Explanations simplify; the methodology page and original paper remain the reference. |
| Comparison | Country, sub-region, sex, age and period comparisons in one workflow | Comparisons are descriptive; differences are not explained causally. |
| Reuse | CSV and chart downloads carrying source, definitions and limitations | Users remain responsible for how they reuse the data. |
| Data literacy | Guidance on reading crude vs age-standardised values and intervals | DIA is not a training course. |
| Portfolio value | Reproducible pipeline, documented decisions, professional repository | Student project, not an official WHO or NCD-RisC product. |

---

## 7. Functional requirements

Each requirement below states *what* must be possible. Page-level behaviour is detailed in PAGE_SPECIFICATIONS.md.

### 7.1 Global behaviour (FR-GEN)

| ID | Requirement | Priority | Status |
|---|---|---|---|
| FR-GEN-01 | The application is organised into a small number of distinct sections, provisionally: **Overview, Explore Africa, Trends & Demographics, Download Center, About the Data**. | Must | [APPROVED] structure; final names in PAGE_SPECIFICATIONS.md |
| FR-GEN-02 | Navigation between sections is persistent and always visible (or one tap away on mobile). | Must | [APPROVED] |
| FR-GEN-03 | Minor interactions (selecting a country, year, indicator, sex or region) update content **within the current section**, without moving to another page. | Must | [APPROVED] |
| FR-GEN-04 | Relevant selections (language and, where meaningful, country, year, indicator) are preserved when moving between sections. | Must for language; Should for other selections | [RECOMMENDATION] on the split |
| FR-GEN-05 | Every view states the indicator, estimate type, sex, age range, year or period, and source. | Must | [APPROVED] |
| FR-GEN-06 | Every numeric estimate shown to users is accompanied by its 95% uncertainty interval, either directly or one interaction away (e.g. tooltip). | Must | [RECOMMENDATION] |
| FR-GEN-07 | Missing values are shown explicitly as "no estimate available", never as zero, blank or an interpolated value. | Must | [APPROVED] |
| FR-GEN-08 | A short, persistent disclaimer states that DIA shows modelled population-level estimates and is not a diagnostic or risk tool. | Must | [APPROVED] |
| FR-GEN-09 | A shareable link reproduces the current section and main selections (e.g. a country profile). | Could | [RECOMMENDATION] — feasibility in TECHNICAL_ARCHITECTURE.md |
| FR-GEN-10 | **Sex-specific estimates rule.** Estimates are always displayed for women or for men, never as a combined national value. No combined women-and-men value is invented or computed, in particular not by a simple average of the two sexes (which would ignore the different sizes of the female and male adult populations). This rule applies to the Overview, maps, rankings, country profiles, trends, sub-regional comparisons and downloads. | Must | [APPROVED] 18 Dec 2026 |
| FR-GEN-11 | Every number, chart, map and download states explicitly which sex it refers to ("Women", "Men"). | Must | [APPROVED] 18 Dec 2026 |

> **Scope of FR-GEN-10.** The rule is based on the files inspected so far, which appear to contain no combined-sex estimate (A-1, PV-1). If the Document 2 inspection finds an official combined estimate published by NCD-RisC, the rule will be reviewed, with the project owner's approval, before any change.

### 7.2 Indicators displayed (FR-IND)

| ID | Requirement | Priority | Status |
|---|---|---|---|
| FR-IND-01 | DIA displays **prevalence of diabetes, adults aged 18+**, in both crude and age-standardised versions. | Must | Columns verified; exact definitions in DATA_DICTIONARY.md |
| FR-IND-02 | DIA displays **proportion of people with diabetes who were treated, adults aged 30+**, in both crude and age-standardised versions. | Should | Columns verified |
| FR-IND-03 | Age-standardised estimates are the **default** for comparisons between countries and over time; crude estimates are available with an explanation of when to use them. | Must | [RECOMMENDATION] — justified in METHODOLOGY.md |
| FR-IND-04 | Age ranges differ between indicators (18+ vs 30+) and must always be displayed with the indicator name. | Must | Verified from source paper |
| FR-IND-05 | Age-specific prevalence is displayed by age group if the ZIP file supports it. | Should | [PENDING VERIFICATION] |
| FR-IND-06 | No indicator absent from the data (e.g. diagnosis rate, glycaemic control, mortality, cost) is displayed or implied. | Must | [APPROVED] |

### 7.3 Overview (FR-OVR)

| ID | Requirement | Priority |
|---|---|---|
| FR-OVR-01 | Introduce DIA's purpose in a few sentences, with the scientific disclaimer. | Must |
| FR-OVR-02 | Show a **limited** set of headline facts (recommended maximum: 3–4). Each states its indicator, **sex (women or men)**, estimate type, year and source. A headline fact either shows women and men side by side or refers to one sex explicitly; it never shows a combined national or continental value (FR-GEN-10). | Must |
| FR-OVR-03 | Provide clear entry points into the other sections (e.g. "Explore a country", "See trends", "Download data"). | Must |
| FR-OVR-04 | Show the geographical coverage summary (e.g. "X of 54 states have estimates"). | Should |

### 7.4 Explore Africa (FR-EXP)

| ID | Requirement | Priority |
|---|---|---|
| FR-EXP-01 | Interactive map of the 54 states coloured by the selected indicator, year and **sex**. The map includes a visible **Women / Men selector** and always displays one sex at a time; its title and legend state which sex is shown. States without estimates are visibly distinguished. | Must |
| FR-EXP-02 | Selecting a country (from the map, a search field or a list) opens its **country profile within the same section**. | Must |
| FR-EXP-03 | A country profile shows, **separately for women and men**: latest estimates with intervals, the 1990–2022 trend, crude vs age-standardised values, and sub-region context. No combined value is shown (FR-GEN-10). | Must |
| FR-EXP-04 | Users can compare several countries in the same workflow, **up to 5 countries at once** ([APPROVED] 18 Dec 2026), for readability. | Must |
| FR-EXP-05 | Users can filter or group countries by sub-region, using the **UN M49 classification, unmodified** ([APPROVED] D-2). | Must |
| FR-EXP-06 | Sub-regions are described by the **distribution of their country estimates** (e.g. median, minimum, maximum, number of countries), **always separately for women and men, never pooling the two sexes** ([APPROVED] D-3, FR-GEN-10). Interpretation rules: (a) comparing distributions is valid; (b) comparing national medians is valid if the interface states that each country has equal weight; (c) a regional prevalence requires population denominators and is not computed in V1.0; (d) a sub-region must never be described as more affected because it contains more countries; (e) an average of national estimates is never presented as a population-weighted regional prevalence. | Must |
| FR-EXP-07 | Ranked lists are produced **for one sex at a time**, show uncertainty intervals, and warn that overlapping intervals do not support firm ranking. | Must |
| FR-EXP-08 | A map boundary disclaimer states that boundaries shown do not imply any position on territorial status. | Must |

### 7.5 Trends & Demographics (FR-TRD)

| ID | Requirement | Priority |
|---|---|---|
| FR-TRD-01 | Show 1990–2022 time series for a selected country, set of countries or sub-region, with uncertainty bands. | Must |
| FR-TRD-02 | Show women vs men side by side for the selected scope, as two distinct series; no combined series (FR-GEN-10). | Must |
| FR-TRD-03 | Show variation across age groups for a selected country and year, if supported by the age-specific data. | Should ([PENDING VERIFICATION]) |
| FR-TRD-04 | Show change between two selected years (absolute difference in percentage points), with the caveat that intervals of the two years may overlap. | Should |
| FR-TRD-05 | Explain in plain language how to read each chart. | Must |

### 7.6 Download Center and contextual downloads (FR-DL)

Downloads are part of DIA's value proposition [APPROVED].

| ID | Requirement | Priority | Status |
|---|---|---|---|
| FR-DL-01 | Download the **processed African dataset(s)** as CSV (global download). | Must | [APPROVED]; public availability depends on the redistribution right (FR-DATA-07) |
| FR-DL-02 | Download the **data behind the current view** as CSV (contextual download, respecting current filters). | Must | [APPROVED]; public availability depends on the redistribution right (FR-DATA-07) |
| FR-DL-03 | Every data download includes, or is accompanied by, metadata: source and citation, indicator definitions, age range, estimate type, units, period, download date, DIA version, and known limitations. | Must | [APPROVED] |
| FR-DL-04 | Download a chart as an image (PNG) with its **title, units, legend and source embedded in the image**, so context survives outside DIA. | Must | [APPROVED]; technique in TECHNICAL_ARCHITECTURE.md |
| FR-DL-05 | Missing values in downloads are encoded explicitly and documented, never filled. | Must | [APPROVED] |
| FR-DL-06 | Downloaded text and labels follow the interface language, or the language policy decided in I18N_GUIDELINES.md. | Should | [DECISION NEEDED] in Document 6 |
| FR-DL-07 | Downloadable **PDF analytical report**, in French and English in V1.0; Arabic PDF in V1.1. Developed only after all Must requirements are complete, so that it cannot compromise the core of DIA. | **Should** | **Presence in V1.0: [APPROVED]** (D-5). **Development priority Should: [APPROVED]** (D-5). Report content limited to one type, the country profile: [APPROVED] 18 Dec 2026. Technique and extra dependency to justify in TECHNICAL_ARCHITECTURE.md |
| FR-DL-08 | Link to the original NCD-RisC download page so users can obtain the complete, unmodified data. | Must | [RECOMMENDATION] |

### 7.7 About the Data (FR-ABT)

| ID | Requirement | Priority |
|---|---|---|
| FR-ABT-01 | Describe NCD-RisC, the 2024 study, and the nature of modelled estimates. | Must |
| FR-ABT-02 | Define every indicator in plain language, including crude vs age-standardised and uncertainty intervals. | Must |
| FR-ABT-03 | List the 54 states in scope, their sub-region, and whether estimates are available. | Must |
| FR-ABT-04 | State the limitations (modelled data, countries with few or no surveys, no causal interpretation, no sub-national data, period ending in 2022). | Must |
| FR-ABT-05 | Give the full citation, licence information and acknowledgements. | Must |
| FR-ABT-06 | Summarise DIA's own processing steps (filtering, classification, any derived calculation). | Must |

### 7.8 Languages (FR-I18N)

| ID | Requirement | Priority | Status |
|---|---|---|---|
| FR-I18N-01 | A language selector offers French, English and Arabic and is reachable from every section. | Must | [APPROVED] |
| FR-I18N-02 | All interface text (navigation, labels, buttons, filters, messages, explanations, chart titles, axes, legends, tooltips) is translated. | Must | [APPROVED] |
| FR-I18N-03 | Arabic uses a right-to-left layout and appropriate Arabic typography. | Must | [APPROVED]; Streamlit feasibility [PENDING VERIFICATION] |
| FR-I18N-04 | Translations are managed centrally; no text is hardcoded in pages. | Must | [APPROVED] |
| FR-I18N-05 | Country and sub-region names are displayed in the selected language, from an authoritative source. **[RECOMMENDATION]** use the official UN names, which exist in Arabic, English and French. | Must | [RECOMMENDATION] |
| FR-I18N-06 | Language choice is preserved during navigation. | Must | [APPROVED] |
| FR-I18N-07 | Numbers, percentages and dates follow a consistent per-language format defined in I18N_GUIDELINES.md. | Must | [APPROVED] |

### 7.9 Data pipeline (FR-DATA)

| ID | Requirement | Priority |
|---|---|---|
| FR-DATA-01 | Original files in `data/raw/` are never modified, overwritten or deleted. | Must |
| FR-DATA-02 | All processing (filtering to the 54 states, reshaping, classification) is done by versioned, re-runnable code that writes to `data/processed/`. | Must |
| FR-DATA-03 | Country coverage of the 54 states is verified and documented **before** analysis begins. | Must |
| FR-DATA-04 | The dashboard reads only processed data; it does not recompute or alter estimates. | Must |
| FR-DATA-05 | Automated checks confirm that values in processed files equal the corresponding raw values. | Must |
| FR-DATA-06 | Only the **specific processed files that the application needs** may be made visible to Git, each listed by name as an exception in `.gitignore`. The rest of `data/processed/` (intermediate and temporary files) and all of `data/raw/` stay ignored. No exception is added before the licence check (PV-6). | Must |
| FR-DATA-07 | The licence check distinguishes two rights: **(1) the right to use** the NCD-RisC data in DIA; **(2) the right to redistribute transformed data publicly**, through GitHub and through the Download Center. If right (2) is not confirmed, processed data are not published on GitHub, and the Download Center links users to the original NCD-RisC files instead of serving DIA's CSV files. **Update 22 Dec 2026: both rights confirmed by NCD-RisC for academic, non-commercial use only, with the attribution statement of DATA_DICTIONARY.md §1.2.** | Must |

---

## 8. Non-functional requirements

| ID | Category | Requirement | Priority |
|---|---|---|---|
| NFR-01 | Scientific integrity | No invented values, indicators or conclusions. Descriptive language only ("estimated prevalence was higher in…"), never causal language. | Must |
| NFR-02 | Transparency | Every figure is traceable to its source file, column and processing step. | Must |
| NFR-03 | Uncertainty | Uncertainty is visible in every chart where estimates are compared. | Must |
| NFR-04 | Usability | A first-time user can find a given country's latest estimate in **under 30 seconds** without instructions (to be tested with at least 3 people). | Should |
| NFR-05 | Visual clarity | Each screen has one primary message; limits on cards, charts and filters per view are set in UX_UI_GUIDELINES.md. | Must |
| NFR-06 | Accessibility | Target **WCAG 2.2 level AA** for colour contrast and text; colour is never the only carrier of meaning. Full AA conformance may be limited by Streamlit's built-in components; gaps are documented. | Must (contrast), Should (other AA criteria) |
| NFR-07 | Responsiveness | Usable on desktop (≥1280 px), tablet (~768 px) and mobile (~375 px) widths. | Must |
| NFR-08 | Multilingual parity | The three languages offer the same content and features; no language is a degraded experience. The V1.0 architecture must already support RTL so that V1.1 adds Arabic without restructuring. | Must ([APPROVED]); AR parity reached in V1.1 (D-1) |
| NFR-09 | Performance | Target: first load under 5 s and view updates under 2 s on the deployed app with a standard connection. Targets to be confirmed after the first prototype. | Should |
| NFR-10 | Reproducibility | A new user can recreate the environment and processed data from the README and `requirements.txt`. | Must |
| NFR-11 | Maintainability | Readable, commented, modular Python code; separation of data processing, translations, charts and pages. | Must |
| NFR-12 | Privacy | No collection of personal or health data; no accounts; no tracking beyond what the hosting platform does by default (to be documented). | Must |
| NFR-13 | Attribution | NCD-RisC citation, its required attribution statement (word for word, DATA_DICTIONARY.md §1.2) and the non-commercial limit displayed in the app, the README and every data download. | Must |
| NFR-14 | Proportionality | No database, authentication, backend server or additional framework unless a concrete need is documented and approved. | Must |

---

## 9. V1 scope

**[APPROVED] delivery model (D-1, 18 Dec 2026):** V1 is delivered in two steps. **V1.0** (target ~27 December 2026) contains everything below except the finalised Arabic experience. **V1.1** adds complete Arabic content and the finalised RTL layout, after translation review (D-6). Other rows remain recommendations until this document is validated.

| Area | In V1 | Notes |
|---|---|---|
| Geographical scope | 54 UN African states; actual coverage documented | [APPROVED] |
| Period | 1990–2022 | As provided by NCD-RisC |
| Indicators | Prevalence 18+ (crude, age-standardised); treated proportion 30+ (crude, age-standardised) | Treatment indicator: Should |
| Breakdowns | Women and men; age groups if available | Age: [PENDING VERIFICATION] |
| Sections | Overview, Explore Africa, Trends & Demographics, Download Center, About the Data | [APPROVED] structure |
| Map | Country-level choropleth | Must |
| Comparisons | Up to 5 countries ([APPROVED]); sub-regions per D-2/D-3 | Partly approved |
| Downloads | CSV (global and contextual) with metadata, subject to FR-DATA-07; PNG charts with embedded context (Must). PDF report in FR/EN (Should) | D-4, D-5 |
| Languages | V1.0: FR and EN complete; multilingual and RTL-ready architecture. V1.1: AR complete with RTL | [APPROVED] (D-1) |
| Documentation | 8 specification documents, README, methodology summary in app | Must |
| Deployment | V1.0 must run locally from a fresh clone; public online deployment is **not required by 27 December** (Could for V1.0, planned afterwards) | [APPROVED] D-4 |

---

## 10. Features explicitly excluded from V1

| Excluded feature | Reason | Could return? |
|---|---|---|
| Individual risk calculator, diagnosis, symptom checker | Out of scope and scientifically inappropriate with population data | No |
| Machine learning, forecasting beyond 2022 | Not scientifically justified with these data in V1; risk of overclaiming | Possibly, only with a documented scientific justification |
| Causal or explanatory analysis (e.g. "prevalence is higher because…") | Descriptive data cannot support causal claims | No, within DIA's current design |
| User accounts, authentication, profiles, saved dashboards | Not needed for a public read-only tool (NFR-14) | Unlikely |
| Database (SQL or NoSQL) | Processed data are small; flat files suffice (to be confirmed in TECHNICAL_ARCHITECTURE.md) | If data volume grows |
| WHO STEPS microdata | Access not granted; requires an institutional Lead Researcher | [FUTURE], after access and compatibility review |
| Additional risk-factor datasets (BMI, blood pressure, etc.) | Scope control | [FUTURE] |
| Sub-national data | Not in NCD-RisC country files | No (with current source) |
| Arabic PDF reports; PDF report types other than the country profile | Arabic PDF layout is technically demanding (D-5) | Arabic PDF in V1.1 |
| Languages beyond FR/EN/AR | Scope control | [FUTURE] |
| Comparison with non-African countries or world average | Keeps African focus; possible context feature later | [FUTURE] — to discuss |

---

## 11. Constraints and assumptions

### 11.1 Constraints

| ID | Constraint | Impact |
|---|---|---|
| C-1 | **Time.** About 9 days from 18 December 2026 (target ~27 December 2026), including this documentation phase. | Main risk to V1. Mitigated by the two-step delivery (D-1): Arabic finalised in V1.1. |
| C-2 | **Team.** One developer, learning data science, assisted by AI tools. | Every feature must be understood by the owner; complexity costs double. |
| C-3 | **Data nature.** Modelled population-level estimates; 25 of 200 countries had no survey data at all and rely more on borrowed information from other countries ([NCD-RisC 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC7616842)). Which African countries are affected is [PENDING VERIFICATION]. | Must be communicated per country where possible. |
| C-4 | **Indicators available.** Only prevalence (18+) and treated proportion (30+) in the country files, separately by sex (combined sex [PENDING VERIFICATION]). | Limits what the Overview and maps can show. |
| C-5 | **Framework.** Streamlit is designed for data apps, not for fine-grained UI control. RTL layout is not documented as a native feature; community workarounds exist ([example](https://discuss.streamlit.io/t/new-component-arabic-support/68508)). Multipage navigation is native via `st.Page` / `st.navigation` ([docs](https://docs.streamlit.io/develop/concepts/multipage-apps/page-and-navigation)). | RTL, responsive behaviour and chart export must be prototyped before being promised. |
| C-6 | **Data publication.** `.gitignore` excludes `data/raw/*` and `data/processed/*` [APPROVED]. A deployed app needs access to processed data. | Resolved by D-4: only the specific processed files used by the application may be added, each by name as a `.gitignore` exception (FR-DATA-06), and only once the redistribution right is confirmed (FR-DATA-07, PV-6). Raw, intermediate and temporary files stay excluded. |
| C-7 | **Environment.** Windows, VS Code, Python 3.14.3, existing `.venv` with pandas, numpy, matplotlib, seaborn, plotly, streamlit installed. | New dependencies need justification. |
| C-8 | **Licensing.** The 2024 paper is published under CC BY 4.0. The licence or terms of the downloadable data files are not stated on the download page. | Resolved 22 Dec 2026: NCD-RisC allows the use and the redistribution described to it, for **academic, non-commercial use only** and with its attribution statement (FR-DATA-07). The paper's CC BY 4.0 licence does not apply to the data files. |

### 11.2 Assumptions

| ID | Assumption | How to confirm |
|---|---|---|
| A-1 | The 13,200-row structure means 200 countries × 2 sexes × 33 years, with no combined-sex rows. | Count unique values of country, sex and year (Document 2 inspection). |
| A-2 | The age-specific ZIP contains prevalence by age group and sex for the same countries and years. | Inspect the extracted CSV (Document 2). |
| A-3 | All or nearly all 54 states have estimates in NCD-RisC. | Match the ISO codes of the 54 states against the files (Document 2). |
| A-4 | ISO-3 codes in the files can be matched to map geometries and UN names. | Check during Document 2 and prototype. |
| A-5 | A free hosting option (e.g. Streamlit Community Cloud) is acceptable when DIA is deployed. | Confirm in TECHNICAL_ARCHITECTURE.md. |
| A-6 | The processed African subset is small enough (thousands of rows) to load in memory without a database. | Measure after processing. |

---

## 12. Success criteria

These are high-level. ACCEPTANCE_CRITERIA.md will turn them into detailed tests.

| ID | Criterion | How it is measured |
|---|---|---|
| SC-1 | Coverage of the 54 states is verified and published in About the Data. | Coverage table exists; each of the 54 states is marked present or absent. |
| SC-2 | Every value shown in DIA equals the corresponding NCD-RisC value. | Automated check over all processed rows: 0 mismatches. |
| SC-3 | Every chart shows title, indicator, estimate type, sex, age range, period, units and source. | Checklist review of every chart: 100% compliant. |
| SC-4 | Uncertainty is visible in every comparison chart. | Checklist review: 100% compliant. |
| SC-5 | Users can find a country profile and its latest estimate quickly. | ≥3 test users succeed in under 30 s. |
| SC-6 | The Must requirements of §7 are implemented. | Requirement-by-requirement check in ACCEPTANCE_CRITERIA.md. |
| SC-7 | All interface text exists in the languages of each release. | V1.0: 0 missing FR/EN keys. V1.1: 0 missing AR keys. |
| SC-8 | (V1.1) Arabic displays right-to-left without broken layout in each section. | Visual check of each section at three screen widths. |
| SC-9 | Downloads carry their context. | Each download type opened outside DIA shows source, definition, period and units. |
| SC-10 | The project is reproducible from a fresh clone. | Following the README on a clean machine produces a running app. |
| SC-11 | No causal or diagnostic claim appears anywhere. | Text review of the app, README and downloads. |
| SC-12 | The owner can explain the key decisions (crude vs age-standardised, intervals, regional method, coverage gaps). | Self-assessment at release, as part of the learning objective. |

---

## 13. Potential future developments

All items below are **[FUTURE]** and require a separate scope discussion.

| Possibility | Precondition |
|---|---|
| Additional PDF report types (e.g. sub-region or comparison reports) | Country profile PDF validated in V1.0/V1.1 |
| Population-weighted sub-regional estimates (optional, considered for V1.1 under D-3) | Approved population source (e.g. UN World Population Prospects) and method; clear statement that no correct uncertainty interval can be derived from the published country intervals |
| Other NCD-RisC risk factors (BMI, blood pressure, cholesterol) for context | Scope approval; careful non-causal presentation |
| WHO STEPS individual-level data | Access granted; ethics and compatibility review |
| Comparison with world or other regions | Agreement that it serves the African focus |
| Translation review by native Arabic- and French-speaking health professionals | Volunteer or partner reviewers |
| Additional languages (e.g. Portuguese, Swahili) | Translation resources |

---

## 14. Open decisions and pending verifications

### 14.1 Decisions needed from the project owner

| ID | Question | Recommendation | Affects |
|---|---|---|---|
| D-1 | ~~How to reconcile the deadline with the full V1 scope?~~ **RESOLVED 18 Dec 2026 — [APPROVED]:** two-step delivery. V1.0 by ~27 December with all five sections, FR and EN complete and an RTL-ready multilingual architecture; Arabic content and RTL finalised in V1.1 after translation review. | — | All documents |
| D-2 | ~~Which sub-regional classification?~~ **RESOLVED 18 Dec 2026 — [APPROVED]: UN M49, unmodified.** Composition for the 54 states: Northern 6, Western 16, Middle (Central) 9, Eastern 18, Southern 5. It is the UN statistical standard, matches the "UN African States" scope and provides official names in Arabic, English and French. Note: M49 calls it "Middle Africa" (UI could display "Central Africa (UN M49: Middle Africa)"), places Sudan in Northern Africa and lists only 5 countries in Southern Africa (Botswana, Eswatini, Lesotho, Namibia, South Africa). The African Union uses a different five-region grouping. | Docs 2, 3, 5 |
| D-3 | ~~How to compare sub-regions?~~ **RESOLVED 18 Dec 2026 — [APPROVED]: option A for V1.0** (rules in FR-EXP-06); population-weighted estimates (option B) may be considered for V1.1. Original recommendation: for V1, describe sub-regions through the **distribution of their country estimates** (e.g. median, minimum, maximum, number of countries), separately for women and men, clearly labelled as such. Do not compute "regional prevalence" without population weights. NCD-RisC's own regional files use different regions and cannot replace M49 sub-regions. | Docs 2, 3, 5 |
| D-4 | ~~Deployment and data access?~~ **RESOLVED 18 Dec 2026 — [APPROVED]:** online deployment is not required by 27 December. When DIA is deployed, only the specific processed files used by the application may be added to Git, each named as a `.gitignore` exception (FR-DATA-06), after confirmation of both the right to use and the right to redistribute (FR-DATA-07). Raw, intermediate and temporary files remain excluded. | — | Docs 2, 7, 8 |
| D-5 | ~~Are PDF analytical reports needed in V1?~~ **RESOLVED 18 Dec 2026 — [APPROVED]:** (1) a PDF report is present in V1.0, in French and English; Arabic PDF in V1.1. (2) Its development priority is Should: it is built after all Must requirements. (3) The report is limited to one type, the country profile ([APPROVED] at validation). | — | Docs 5, 7 |
| D-6 | ~~Who can review the Arabic health terminology?~~ **RESOLVED 18 Dec 2026 — [APPROVED]:** the project owner will find an Arabic-speaking reviewer. Review of Arabic health terminology is a precondition for releasing V1.1. Reviewer name and availability still to be confirmed. | — | Doc 6, Doc 8 |

### 14.2 Items pending verification (Document 2 inspection)

| ID | Item |
|---|---|
| PV-1 | Exact year range and unique values of `Sex` and `Age` in both CSVs. |
| PV-2 | Number of unique entities and whether all are countries (no regional rows). |
| PV-3 | Which of the 54 states are present (by ISO-3 code) in each file. |
| PV-4 | Structure, age groups and indicators of the age-specific file inside the ZIP. |
| PV-5 | Missing-value conventions in each file. |
| PV-6 | Licence or terms of use of the NCD-RisC data files, answering separately: (1) may the data be used in DIA? (2) may transformed data be redistributed publicly (GitHub, Download Center), and under which attribution conditions? **Resolved 22 Dec 2026: yes to both, academic non-commercial use only, with the required attribution (DATA_DICTIONARY.md §1.2).** |
| PV-7 | Which African countries had no survey data in the NCD-RisC model (supplementary material of the paper). |

---

## 15. Traceability to the other documents

| This document defines… | Detailed in… |
|---|---|
| Indicators and data coverage | DATA_DICTIONARY.md |
| Default estimate type, regional method, uncertainty | METHODOLOGY.md |
| Visual clarity limits, accessibility targets | UX_UI_GUIDELINES.md |
| Sections, interactions, downloads per section | PAGE_SPECIFICATIONS.md |
| Language behaviour, country names, formats | I18N_GUIDELINES.md |
| Navigation, state, downloads, deployment, data access | TECHNICAL_ARCHITECTURE.md |
| Success criteria as tests | ACCEPTANCE_CRITERIA.md |

---

## 16. References

- NCD Risk Factor Collaboration (NCD-RisC). Worldwide trends in diabetes prevalence and treatment from 1990 to 2022: a pooled analysis of 1108 population-representative studies with 141 million participants. *The Lancet*. 2024;404(10467):2077–2093. https://doi.org/10.1016/S0140-6736(24)02317-1 (open access, CC BY 4.0; correction published in *Lancet* 2025;405(10485):1146).
- NCD-RisC diabetes data downloads: https://ncdrisc.org/data-downloads-diabetes.html
- United Nations Statistics Division, Standard country or area codes for statistical use (M49): https://unstats.un.org/unsd/methodology/m49/
- Streamlit documentation, multipage apps with `st.Page` and `st.navigation`: https://docs.streamlit.io/develop/concepts/multipage-apps/page-and-navigation
- Web Content Accessibility Guidelines (WCAG) 2.2: https://www.w3.org/TR/WCAG22/

---

*End of PROJECT_REQUIREMENTS.md v1.1 — v1.0 validated 18 Dec 2026; v1.1 licence answer, 22 Dec 2026.*

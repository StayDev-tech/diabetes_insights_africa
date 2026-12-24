# TECHNICAL_ARCHITECTURE.md — Diabetes Insights Africa (DIA)

| Field | Value |
|---|---|
| Document | 7 of 8 — Technical Architecture |
| Version | 1.5 (v1.0 validated 21 Dec 2026 — decisions TA-1 to TA-11 approved; v1.1 = dark theme in §12.1, 22 Dec 2026; v1.2 = licence confirmed, 22 Dec 2026; v1.3 = names of the export modules, v1.4 = two server settings found in M6, v1.5 = PDF country profile as built in M7, 24 Dec 2026) |
| Date | 2026-12-21 |
| Owner | Stay (project owner) |
| Status | **Validated by the project owner on 21 Dec 2026** |
| Depends on | PROJECT_REQUIREMENTS.md v1.0, DATA_DICTIONARY.md v1.1, METHODOLOGY.md v1.0, UX_UI_GUIDELINES.md v1.0, PAGE_SPECIFICATIONS.md v1.0, I18N_GUIDELINES.md v1.0 |
| Next document | ACCEPTANCE_CRITERIA.md |

---

## 0. How to read this document

### 0.1 Purpose

The six previous documents say **what** DIA must do, **with which data**, **by which scientific rules**, **with which look**, **on which pages** and **in which languages**. This document says **how it will be built**: the tools, the folder structure, the data pipeline, the application's internal organisation, and how each earlier requirement is implemented.

It also does something the earlier documents could not: it **checks** the technical assumptions they made against the real, current capabilities of Streamlit, Plotly and the other libraries (state of December 2026). Where reality differs from an earlier document, the difference is listed explicitly in §22.

This document contains **no application code**. Short names of functions, files or settings are given only to make the structure concrete. Nothing described here exists yet in the local repository.

### 0.2 Labels

| Label | Meaning |
|---|---|
| **[APPROVED]** | Decided by the project owner (here or in an earlier document) |
| **[RECOMMENDATION]** | Proposed in this document; awaits approval |
| **[VERIFIED — source, date]** | Fact checked in official documentation or package metadata on the date given |
| **[REPORTED]** | Stated by community users, not by official documentation; plausible but unconfirmed |
| **[SPIKE]** | Cannot be settled by reading documentation; must be confirmed by a short prototype test (§19) at the start of implementation |
| **[PENDING VERIFICATION]** | Depends on information not yet available (e.g. the NCD-RisC licence answer) |
| **[FUTURE]** | Not in V1.0 |

### 0.3 What "verified" means here

A documentation page proves that a feature **exists**; it does not prove that the feature **behaves well in DIA's exact situation** (Arabic, mobile width, map clicks, exported images). Features whose behaviour matters for a Must requirement are therefore marked [SPIKE] even when they are documented. Spikes are tiny throw-away tests, run only after this document and ACCEPTANCE_CRITERIA.md are approved and you have authorised implementation.

---

## 1. Architectural principles

| # | Principle | Source |
|---|---|---|
| AP-1 | **Proportionality.** No database, no backend server, no authentication, no extra web framework. Flat files and one Streamlit application | NFR-14 [APPROVED] |
| AP-2 | **Raw data are read-only.** The application never reads `data/raw/`; only the pipeline does, and it never modifies, moves or extracts anything there | FR-DATA-01/02, DD §14.3 [APPROVED] |
| AP-3 | **One-way flow.** raw files → pipeline → processed files → application → user. The application never writes data files | FR-DATA-02 [APPROVED] |
| AP-4 | **Separation of concerns.** Data, scientific rules, translations, charts, exports and pages live in separate modules; a page only assembles them | NFR-11 [APPROVED] |
| AP-5 | **Scientific rules in one place.** Every METHODOLOGY rule that produces a number or a sentence (medians, interval overlap, headline facts, change in percentage points) is implemented once, as a plain function with automated tests, never re-implemented inside a page | NFR-01, NFR-02 [APPROVED] |
| AP-6 | **Language-neutral values.** Internally, everything is a code (`CMR`, `women`, `age_standardised`). Display text is produced at the last moment, in the active language | I18N §3 [APPROVED] |
| AP-7 | **Direction-neutral design.** Language direction (`ltr`/`rtl`) is declared in one place and read everywhere, so that Arabic (V1.1) needs no restructuring | NFR-08 [APPROVED] |
| AP-8 | **Same figure on screen and in exports.** A chart is built once; downloads reuse that exact figure and only add the export elements (source line, white background) | FR-DL-04, UX §13.5 [APPROVED] |
| AP-9 | **Reproducibility.** Exact package versions, recorded input fingerprints and a build manifest allow anyone to rebuild the processed data and get identical values | NFR-10 [APPROVED] |
| AP-10 | **Fewest dependencies that do the job.** A library is added only when the standard library, pandas, Streamlit or Plotly cannot do the task reasonably | Project instructions §5 |

---

## 2. Verified technical context (December 2026)

### 2.1 Current versions [VERIFIED — PyPI, 21 Dec 2026]

| Package | Latest version | Release date | Requires Python |
|---|---|---|---|
| streamlit | 1.68.0 | 2026-12-01 | ≥ 3.11 |
| plotly | 7.2.0 | 2026-11-24 | ≥ 3.10 |
| kaleido (static image export for Plotly) | 1.5.2 | 2026-11-18 | ≥ 3.9 |
| pandas | 3.1.2 | 2026-11-30 | ≥ 3.11 |
| fpdf2 (PDF generation) | 2.9.0 | 2026-10-29 | ≥ 3.11 |
| uharfbuzz (text shaping for Arabic in fpdf2) | 0.57.0 | 2026-10-23 | ≥ 3.11 |

Consequences:
- **Python 3.11 or later is required** (Streamlit, pandas and fpdf2 all require it). Your local pandas is 3.1.2 (inspection report, 18 Dec), so your Python is at least 3.11; the exact version is [PENDING VERIFICATION] and will be recorded in the README.
- Streamlit 1.68.0 bundles **plotly.js ^4.3.0** in its web interface [VERIFIED — Streamlit source `frontend/lib/package.json`, tag 1.68.0]. Plotly.py 7.2.0 bundles **plotly.js 4.1.1**, which Kaleido uses for exported images [VERIFIED — plotly.py source, tag v7.2.0]. The two are the same major version; small rendering differences between screen and export are possible and are checked in spike SP-5.

### 2.2 Capability verification matrix

This table answers every point that the earlier documents left [PENDING VERIFICATION] "in Document 7".

| # | Question (origin) | Finding | Status | Consequence for DIA |
|---|---|---|---|---|
| CV-1 | Top navigation (UX §10, PS §2.1) | `st.navigation(position="top")` places pages in the app's top header; sections become collapsible items [VERIFIED — Streamlit docs, st.navigation]. Release 1.67.0 improved keyboard navigation of the top bar and mentions an overflow menu [VERIFIED — 2026 release notes]. Behaviour at 375 px width and in RTL is **not documented** | [SPIKE] SP-1 | Top navigation in V1.0; sidebar fallback already approved (UX §10.2) |
| CV-2 | Column stacking on narrow screens (UX §16) | `st.columns` stacks columns when the viewport is ≤ 640 px wide (`wrap=True`, the default) [VERIFIED — st.columns docs] | Verified | Layouts are designed for "side by side ≥ 641 px, stacked below". Do not nest columns more than once (official advice) |
| CV-3 | Tabs compute hidden content (PS P-6) | **Changed since PS was written.** By default all tab content still runs, but `st.tabs(..., on_change="rerun")` with an `if tab.open:` guard now runs only the selected tab; tabs can also be synchronised with the URL (`bind="query-params"`, since 1.65.0) [VERIFIED — st.tabs docs; controlling-reruns docs; 2026 release notes] | Verified | The approved segmented control remains valid, but the performance argument no longer separates the two options. Decision TA-4 |
| CV-4 | Segmented control behaviour | `st.segmented_control` supports `required=True` (no accidental deselection), `format_func` (translated labels while values stay codes), `bind="query-params"` and `wrap` [VERIFIED — st.segmented_control docs] | Verified | Matches PS P-6 needs |
| CV-5 | Shareable links (FR-GEN-09, Could) | `st.query_params` follows the URL, including browser back/forward (1.65.0); many widgets, `st.tabs` and `st.expander` can be bound to URL parameters with `bind="query-params"` [VERIFIED — 2026 release notes, widget docs] | Verified | Shareable links are feasible natively, with little extra code. Decision TA-10 |
| CV-6 | Browser language detection (I18N LS-3) | `st.context.locale` returns the browser's `navigator.language` (e.g. `fr-FR`) [VERIFIED — st.context docs]. Availability on the very first run is not documented | [SPIKE] SP-2 | Use it when available; otherwise default to English |
| CV-7 | Native RTL / page `lang` attribute (I18N RTL-C, FR-I18N-03) | No RTL mode, no `dir` and no `lang` option in `config.toml` or `st.set_page_config` [VERIFIED — config.toml docs; 2026 release notes contain no RTL/lang entry]. Community solutions inject CSS (`direction: rtl`) and report a brief left-to-right flicker when changing pages [REPORTED — Streamlit forum, Feb 2024]. A third-party package (`streamlit-arabic-support-wrapper`, last release June 2024) only realigns text | [SPIKE] SP-3 | RTL must be built by DIA with a controlled CSS layer (§10.5). Arabic ships in V1.1, but the spike runs during V1.0 to remove the risk early |
| CV-8 | Page language for screen readers (WCAG 3.1.1, level A) | Streamlit's HTML page declares a fixed language; changing it needs a script running in the page [REPORTED]. This also affects **French in V1.0**, not only Arabic | [SPIKE] SP-3 | If not feasible, DIA marks its own content blocks with the right language and documents the gap (NFR-06 allows documented gaps) |
| CV-9 | Custom fonts (UX §5, Inter + Noto Sans Arabic) | Fonts can be self-hosted: `[[theme.fontFaces]]` in `config.toml` with `family`, `url`, `weight`, `style` and `unicodeRange`; files in a `static/` folder with `server.enableStaticServing = true`; comma-separated fallback lists allowed [VERIFIED — Streamlit font customisation docs] | Verified; mixing Latin and Arabic fonts [SPIKE] SP-3 | Self-host both fonts; no call to Google Fonts (privacy, offline use) |
| CV-10 | Theme colours | `config.toml [theme]` supports `primaryColor`, `backgroundColor`, `secondaryBackgroundColor`, `textColor`, `linkColor`, `borderColor`, `chartCategoricalColors`, `chartSequentialColors`, `baseFontSize`, `showWidgetBorder` [VERIFIED — config.toml docs] | Verified | UX tokens map directly to the theme (§12.1) |
| CV-11 | Map click to open a country (PS §6.2) | `st.plotly_chart(..., on_select="rerun")` returns selected points [VERIFIED — st.plotly_chart docs]. Selection on **choropleth** layers works [REPORTED — Streamlit forum, user-confirmed]. The exact fields returned for a clicked country are not documented | [SPIKE] SP-4 | Map click in V1.0 if SP-4 passes; the country selector always remains as the accessible alternative (UX §14.3) |
| CV-12 | Map base geometry (DD §6.5) | Plotly's geographic charts download their base map at run time from `https://cdn.plot.ly/un/` (United Nations geodata, introduced in plotly.js 3.1) [VERIFIED — plotly.js source `plot_config.js`, v4.3.0; Plotly blog]. A community report says South Sudan did not appear in one plotly version [REPORTED, unresolved] | [SPIKE] SP-4 | Use the built-in UN base map; check that all 54 states (especially SSD, SDN) and Western Sahara display correctly; fallback in §11.4 |
| CV-13 | Hatching for "no estimate" areas (UX U-7) | Plotly **choropleth traces do not support pattern fills** (marker has only `line` and `opacity`) [VERIFIED — Plotly choropleth reference; confirmed by a Plotly team member, Dec 2025] | Verified: **not possible natively** | Divergence with UX U-7. Decision TA-3 |
| CV-14 | Number formatting in Plotly (I18N §9.4) | `layout.separators` sets decimal and thousands characters per figure; Plotly's own locale files (month names) must be loaded separately in the page [VERIFIED — Plotly configuration docs] | Verified | DIA formats numbers itself (I18N §9.1) and sets `separators` per language; no Plotly locale file needed because DIA's axes show years and percentages, not dates |
| CV-15 | PNG export of charts (FR-DL-04) | Kaleido ≥ 1.0 exports Plotly figures but **requires Chrome or Chromium installed on the machine**; it can download one (`plotly_get_chrome`, or `kaleido.get_chrome_sync()`); `kaleido.start_sync_server()` keeps one Chrome open to avoid restarting it for each image [VERIFIED — Plotly static image export docs; Kaleido PyPI page]. Plotly 7 removed support for Kaleido < 1.0 [VERIFIED — Plotly v7 migration guide] | Verified; speed and fonts [SPIKE] SP-5 | Server-side PNG export with Kaleido. Decision TA-5 |
| CV-16 | Download only when clicked | `st.download_button` accepts a function as `data`; it is executed only when the user clicks. `on_click="ignore"` avoids a rerun [VERIFIED — st.download_button docs] | Verified | PNG/PDF are generated only on demand, so pages stay fast |
| CV-17 | PDF with Arabic (FR-DL-07, V1.1) | fpdf2 embeds TrueType/OpenType fonts and, with `set_text_shaping(True)` (uses uharfbuzz), shapes Arabic letters and applies the Unicode bidirectional algorithm [VERIFIED — fpdf2 Unicode docs] | Verified (V1.1 use) | fpdf2 for the PDF. Decision TA-6 |
| CV-18 | Streamlit's chart recommendation | Streamlit's documentation now recommends `st.echarts_chart` for new charts and `st.plotly_chart` for specific needs; Plotly is **not deprecated**. ECharts cannot register GeoJSON maps, so it cannot draw DIA's choropleth [VERIFIED — Streamlit "Choosing and using charts" docs] | Verified | Plotly for all charts, including the map. Decision TA-1 |
| CV-19 | Automated app tests | `streamlit.testing.v1.AppTest` runs an app without a browser, supports `st.navigation` multipage apps (`switch_page`), and lets tests set session state and query parameters [VERIFIED — Streamlit app-testing docs] | Verified | Smoke tests for every page and language (§16) |
| CV-20 | Error details and toolbar | `client.showErrorDetails` accepts `"full"`, `"stacktrace"`, `"type"`, `"none"`; `client.toolbarMode` accepts `"auto"`, `"developer"`, `"viewer"`, `"minimal"`; `browser.gatherUsageStats` defaults to `true` [VERIFIED — config.toml docs] | Verified | Privacy and public-facing settings in §15 |
| CV-21 | Hosting (A-5, D-4) | Streamlit Community Cloud runs on Debian 11, installs Python packages from `requirements.txt` and system packages from `packages.txt`, hosts apps in the United States, and needs the data files in the repository [VERIFIED — Community Cloud docs] | Verified (not needed for V1.0, D-4) | Deployment prerequisites in §18 |

---

## 3. Technology stack

### 3.1 Chosen stack [RECOMMENDATION unless marked]

| Layer | Tool | Why | Alternatives considered |
|---|---|---|---|
| Language | Python ≥ 3.11 | [APPROVED] framework language; required by Streamlit 1.68 | — |
| Web application | Streamlit | [APPROVED] (Doc 1 §1) | — |
| Data handling | pandas | Already installed; data are small (≈ 60,000 rows in total) | Polars: faster, but unnecessary at this size and a new tool to learn |
| Charts and map | **Plotly** (one library for everything) | Only candidate that covers choropleth maps, map clicks, interval bands, small multiples and server-side image export together (CV-11, CV-15, CV-18) | ECharts (Streamlit's new default): no GeoJSON maps. Altair: no click on maps, export also needs extra tools. Two libraries would mean two styles to maintain |
| PNG export | Kaleido 1.x + Chrome | Official Plotly exporter (CV-15) | Browser "camera" button of Plotly: no guarantee that title, source and legend are inside the image (§13.3) |
| PDF | **fpdf2** | Pure Python, light, embeds fonts, supports Arabic shaping and bidi (CV-17) | WeasyPrint (HTML → PDF): excellent typography but needs system libraries (Pango) that are hard to install on Windows. ReportLab: no built-in Arabic shaping |
| Data files | **CSV** for processed tables + a JSON build manifest | Human-readable, diff-able, opens in Excel, no extra dependency; files are small | Parquet: keeps data types, smaller, but needs `pyarrow` and cannot be inspected by eye. Decision TA-7 |
| Translations | JSON (short strings) + Markdown (long texts) | [APPROVED] I-2 | — |
| Tests | pytest + Streamlit AppTest | Standard; AppTest needs no browser (CV-19) | — |

### 3.2 What is deliberately **not** used

| Not used | Reason |
|---|---|
| A database (SQLite, PostgreSQL…) | Two small tables fit in memory (NFR-14, DD §14.2) |
| A Streamlit "community component" for navigation, maps or RTL | Third-party components add maintenance risk; native features suffice (CV-1, CV-11) unless a spike fails |
| Google Fonts or any external font service | Privacy (NFR-12) and offline use; fonts are self-hosted (CV-9) |
| Machine learning | Not justified by DIA's descriptive scope (Doc 1 §10) |
| Folium / Leaflet maps | Would add a second mapping technology and an external tile provider; Plotly's map suffices |

---

## 4. System overview

```
   ┌─────────────────────────────┐
   │ data/raw/ (git-ignored,     │   NCD-RisC files, never modified
   │ read-only)                  │   (2 CSV + 1 ZIP, SHA-256 recorded)
   └──────────────┬──────────────┘
                  │  read by
                  ▼
   ┌─────────────────────────────┐
   │ pipeline/  (run by hand)    │   checks fingerprints, filters 54 states,
   │                             │   renames, reshapes, validates V-1…V-12
   └──────────────┬──────────────┘
                  │  writes
                  ▼
   ┌─────────────────────────────┐     ┌──────────────────────────────┐
   │ data/processed/             │     │ data/reference/              │
   │  country_estimates.csv      │     │  countries_africa.csv        │
   │  age_specific_estimates.csv │     │  (DIA-authored, committed)   │
   │  build_manifest.json        │     └──────────────┬───────────────┘
   └──────────────┬──────────────┘                    │
                  │  read (cached) by                 │
                  ▼                                   ▼
   ┌───────────────────────────────────────────────────────────────┐
   │ Streamlit application                                         │
   │  streamlit_app.py → language, theme, navigation               │
   │  app_pages/ (5 sections) → assemble modules from dia/:        │
   │    data · methods · i18n · charts · exports · ui              │
   └──────────────┬───────────────────────────────┬────────────────┘
                  │ web page                      │ downloads on click
                  ▼                               ▼
           User's browser                 CSV + metadata · PNG · PDF
           (Plotly base map from cdn.plot.ly/un/)
```

The pipeline and the application are **two separate programs** sharing one definition of the data structure (§5.3). The application can run without the raw files, as long as the processed files exist.

---

## 5. Repository structure

### 5.1 Target structure [RECOMMENDATION — decision TA-8]

```
diabetes_insights_africa/
├── streamlit_app.py              ← entry point: page config, language, theme, navigation
├── app_pages/                    ← one file per section (thin: assembles modules)
│   ├── overview.py
│   ├── explore_africa.py
│   ├── trends_demographics.py
│   ├── download_center.py
│   └── about_data.py
├── dia/                          ← DIA's own Python package (no page code)
│   ├── __init__.py
│   ├── settings.py               ← paths, constants, feature flags (e.g. CSV downloads on/off)
│   ├── schema.py                 ← column names, codes, age-group order: shared by pipeline and app
│   ├── data/                     ← loading processed tables (cached) and simple queries
│   ├── methods/                  ← METHODOLOGY rules: summaries, interval overlap, change, headline facts
│   ├── i18n/                     ← translation lookup, language/direction, number formatting
│   ├── charts/                   ← Plotly template from UX tokens; one builder per chart type; map
│   ├── exports/                  ← CSV + metadata, PNG (Kaleido), PDF (fpdf2)
│   └── ui/                       ← reusable display pieces (KPI card, callout, interval text), CSS layer
├── i18n/                         ← translation content, edited by translators
│   ├── en.json · fr.json · ar.json
│   ├── glossary.csv
│   └── content/{en,fr,ar}/*.md   ← long texts (About the Data, method notes)
├── static/
│   └── fonts/                    ← Inter, Noto Sans Arabic (+ licence files)
├── .streamlit/
│   └── config.toml               ← theme, fonts, privacy and server settings
├── pipeline/
│   ├── build_processed_data.py   ← runs P-1…P-11 and V-1…V-12
│   └── checks.py                 ← validation checks, also used by tests
├── scripts/
│   └── check_translations.py     ← completeness and placeholder checks (I18N §15)
├── data/
│   ├── raw/                      ← git-ignored, never modified
│   ├── processed/                ← git-ignored except files explicitly listed (FR-DATA-06)
│   └── reference/
│       └── countries_africa.csv  ← committed (DIA-authored reference table)
├── tests/                        ← pytest: pipeline, methods, i18n, formatting, app smoke tests
├── docs/                         ← the 8 specification documents + evidence/
├── notebooks/                    ← exploration only; never imported by the app
├── images/branding/              ← logo
├── requirements.txt              ← exact versions for running the app and pipeline
├── requirements-dev.txt          ← test tools (pytest)
├── README.md
└── .gitignore
```

### 5.2 Why this layout

| Choice | Reason |
|---|---|
| Entry point at the repository root | Streamlit serves `static/` from the entry point's folder (CV-9) and Community Cloud reads `.streamlit/config.toml` from the root (CV-21). Keeping both at the root removes path problems locally and when deployed |
| Pages in `app_pages/`, not `pages/` | `pages/` is Streamlit's legacy automatic multipage folder; DIA declares its pages explicitly with `st.navigation`, so a different name avoids confusion (this is also the name used in Streamlit's own examples) |
| A `dia/` package separate from pages | The scientific rules, formatting and charts can be tested without starting the app (AP-4, AP-5) |
| `i18n/` content at the root, separate from `dia/i18n/` code | Translators and the Arabic reviewer edit text files without opening code folders. **This replaces the provisional `app/i18n/` location shown in I18N §4** (that document deferred the final location to this one) |
| `data/reference/` separate from `data/processed/` | The reference table is written by DIA, not derived from NCD-RisC files, so it is committed normally and is not affected by the data licence question |
| `notebooks/` never imported | Notebooks are for exploration; anything the app needs is moved into `dia/` and tested |

### 5.3 One definition of the data structure

`dia/schema.py` holds the column names, allowed codes (`women`/`men`, estimate types), the ordered list of 15 age groups, and the expected row counts (7,128 and 53,460). Both the pipeline (when writing) and the application (when reading) use it, so the two can never disagree silently. The pipeline is run from the repository root (e.g. `python -m pipeline.build_processed_data`) so that it can import `dia` without any path manipulation.

### 5.4 Git rules [APPROVED principles, FR-DATA-06/07]

| Path | In Git? |
|---|---|
| `data/raw/*` | Never |
| `data/processed/*` | No, except files listed **one by one** as exceptions in `.gitignore`, now that the right to redistribute is confirmed (PV-6, 22 Dec 2026): `country_estimates.csv`, `age_specific_estimates.csv` and `build_manifest.json`. Terms and attribution: `data/README.md` |
| `data/reference/countries_africa.csv` | Yes |
| `static/fonts/*` | Yes, with their licence files (both fonts are distributed under the SIL Open Font License; to be confirmed from the downloaded packages) |
| `.streamlit/secrets.toml` | Never (DIA needs no secrets; the rule prevents accidents) |

No `.gitignore` change is made during the documentation phase.

---

## 6. Data pipeline

### 6.1 Role

The pipeline turns the three raw NCD-RisC files into the two processed tables of DD §14.2 and proves that nothing in the estimates was changed. It runs **on demand, by hand**, on your machine, not when the app starts. Building once and reading many times keeps the app fast and keeps raw data away from it.

### 6.2 Steps [APPROVED content — DD §14.1; implementation RECOMMENDATION]

| Step | What happens | Requirement |
|---|---|---|
| 1 | Compute SHA-256 of each raw file and compare with DD §1.3; **stop with a clear message** on any mismatch | P-1, V-1 |
| 2 | Read the two country CSV files; read the age-specific CSV **directly from inside the ZIP, in memory** (no extraction, no temporary file), recognising `"NA"` as missing | P-2 |
| 3 | Check the 11 expected column names in each file | V-2 |
| 4 | Keep the 54 ISO3 codes of the reference table | P-3, V-3 |
| 5 | Rename columns to the short names of `dia/schema.py`; split `Age` into `estimate_type` / `age_group`; normalise `Sex` to `women`/`men`; order age groups | P-4…P-7 |
| 6 | Add `m49_subregion_key` from the reference table | P-8 |
| 7 | Keep proportions 0–1, never round | P-9 |
| 8 | Run checks V-3…V-11 (years, sexes, row counts, duplicates, ranges, interval order, structural missing values) | METHODOLOGY §4.2 |
| 9 | Compare every processed value with its raw value (exact equality) | P-10, V-12, FR-DATA-05 |
| 10 | Write `country_estimates.csv`, `age_specific_estimates.csv` and `build_manifest.json` to `data/processed/` | P-11 |

**All checks must pass before anything is written.** If one fails, the pipeline writes nothing and reports which check failed and on which rows. This prevents a half-built or wrong dataset from ever reaching the app.

### 6.3 Build manifest

`build_manifest.json` records, for traceability (NFR-02, METHODOLOGY §15.2):

- the name, size and SHA-256 of each raw file used, and the download date (18 Dec 2026);
- the date and time of the build;
- the versions of Python and pandas used;
- the row count of each processed table and the result of each check V-1…V-12;
- the DIA version;
- the NCD-RisC attribution statement and the terms of use (v1.2).

The app's About the Data page and every download's metadata read the source information from this manifest, so the displayed information always matches the data actually loaded.

### 6.4 CSV conventions for processed files [RECOMMENDATION — decision TA-7]

UTF-8, comma separator, `.` as decimal mark, empty cell for missing values, full precision (no rounding), one header row with the schema names. These are **internal** files for the app; the files offered to users in the Download Center follow I18N §13 (percentages, `_pct` columns, UTF-8 with BOM), and are produced by `dia/exports/` from the processed data.

### 6.5 Reproducing the data (README content)

1. Download the three files from NCD-RisC (exact page and file names listed in DD §1).
2. Place them unchanged in `data/raw/`.
3. Install the environment from `requirements.txt`.
4. Run the pipeline from the repository root.
5. The pipeline confirms the fingerprints and the 12 checks, then writes the processed files.

---

## 7. Data access in the application

| # | Rule | Status |
|---|---|---|
| DA-1 | Processed tables and the reference table are loaded once per server process with `st.cache_data`, with explicit column types taken from `dia/schema.py` | [RECOMMENDATION] |
| DA-2 | At load time the app re-checks cheaply: expected columns, row counts and the manifest's check results. If processed files are missing or inconsistent, every page shows a translated message ("DIA's data have not been prepared yet; see README") instead of an error | [RECOMMENDATION] |
| DA-3 | Pages never filter data with ad-hoc code; they call query functions in `dia/data/` (e.g. "estimates for one country, one sex, all years") that return small tables | [RECOMMENDATION] |
| DA-4 | Display names are joined at display time from the reference table in the active language; tables never store translated names (DD §14.2) | [APPROVED] |
| DA-5 | Values stay proportions 0–1 in memory; conversion to percentages happens only in the formatting and export functions (DD §5, I18N §9.1) | [APPROVED] |
| DA-6 | The data-availability flag (METHODOLOGY §8.2) is read from a column added to the reference table **only after** PV-7 is confirmed; until then the flag is not displayed | [RECOMMENDATION]; adding the column is a minor future DD update |

Memory: the two tables together take a few megabytes in memory, far below any limit (DD §14.2).

---

## 8. Methods layer (scientific rules as code)

Each rule of METHODOLOGY.md that produces a number, a comparison or a generated sentence is one function in `dia/methods/`, with tests built from small hand-checked examples.

| Function area | METHODOLOGY / PS reference | Notes |
|---|---|---|
| Difference in percentage points between two values | §7.1, T-2 | Never relative change (§7.2) |
| Interval relationship: "overlap" / "do not overlap" | §7.5 [APPROVED] | Returns a code, never the words "significant" or "clearly" |
| Sub-region summary: median, minimum, maximum, number of countries | §9.1–9.3, D-3 | Equal weight per country; never labelled regional prevalence |
| Africa-wide summary | §9.5 | Same rules as sub-regions |
| Headline facts HF-1…HF-4 | PS §5.1 | HF-4 = 2022 > 1990 **and** intervals do not overlap [APPROVED P-2] |
| Ranking helpers | §8.3 | With interval display, never as a "league table" |
| Guards | §7.3, FR-GEN-10 | Any attempt to combine women and men or to compute a weighted regional prevalence raises an error by design |

Generated sentences are built from **translation templates** filled with values formatted by `dia/i18n/`, so the scientific wording approved in METHODOLOGY §14.1 exists once per language, in the translation files (I18N §5).

---

## 9. Application structure

### 9.1 What happens on each run

Streamlit re-executes the script from top to bottom after every user interaction. The entry point therefore does the following, in order, every time:

1. **Page configuration** (title, icon, wide layout).
2. **Language**: read from the session; on the very first run, from the URL (`?lang=`) if present, else from the browser (`st.context.locale`, CV-6), else English. Arabic is accepted only when released (LS-7, [APPROVED] I-8).
3. **Direction and CSS layer**: read `ltr`/`rtl` for the language (AP-7) and inject DIA's CSS (fonts fallback, spacing, RTL rules) (§12.3).
4. **Shared header**: logo, language selector (visible on every page, LS-1).
5. **Navigation**: build the five pages with translated titles and language-neutral URL paths (`overview`, `explore`, `trends`, `downloads`, `about`) and display them at the top (CV-1).
6. **Run the selected page**.
7. **Shared footer**: citation (NFR-13), DIA version, data download date (from the manifest).

### 9.2 Pages and sub-views

| Section (PS) | File | Sub-views |
|---|---|---|
| A Overview | `overview.py` | — |
| B Explore Africa | `explore_africa.py` | Map · Country profile · Compare · Sub-regions |
| C Trends & Demographics | `trends_demographics.py` | Trends · Women and men · Age groups |
| D Download Center | `download_center.py` | — |
| E About the Data | `about_data.py` | — |

Sub-views are chosen with a segmented control [APPROVED P-6]; only the selected sub-view's code runs (CV-3, CV-4). See decision TA-4 for the updated reasoning.

### 9.3 State model [RECOMMENDATION]

| State | Stored as | Shared across pages? | In shareable URL (if TA-10)? |
|---|---|---|---|
| Language | code `en`/`fr`/`ar` | Yes | Yes (`lang`) |
| Sex | `women`/`men` (default `women`, [APPROVED P-1]) | Yes | Yes |
| Estimate type | `age_standardised`/`crude` | Yes | Yes |
| Indicator | `prevalence`/`treated` | Yes | Yes |
| Year | integer | Yes | Yes |
| Selected country | ISO3 | Yes | Yes |
| Comparison countries | list of up to 5 ISO3 ([APPROVED] 5 max) | Yes | Yes |
| Sub-view | code | Per section | Yes |

Rules:
- **Widget values are always codes**; labels are produced by `format_func` in the active language. This is what allows a language change to keep every selection (LS-5): the selected value `CMR` does not change when its label changes from "Cameroon" to "Cameroun". Whether Streamlit keeps a widget's value when only its labels change is [SPIKE] SP-2; if not, the codes are kept in DIA's own session variables and the widgets are re-seeded from them.
- Shared selections live in `st.session_state` so that moving between sections keeps them (FR-I18N-06, PS §2.4).

### 9.4 Interaction with the map [SPIKE SP-4]

Clicking a country on the map selects it and opens its profile (PS §6.2). The click is read from the chart's selection result. The country selector next to the map does the same thing and remains the keyboard- and screen-reader-accessible path (UX §14.3).

---

## 10. Internationalisation implementation

### 10.1 Translation lookup [APPROVED principles I18N §3–5; implementation RECOMMENDATION]

- One function, `t(key, **values)`, returns the text for the active language, inserts the named values, and applies direction isolation around inserted values (I18N BD-1).
- Translation files are loaded once (cached).
- **Missing key at run time**: English text is shown, never the raw key or an empty space, and the event is logged (I18N MT-2).
- Long texts: `content/<lang>/<name>.md`, with English fallback plus the note "This text is not yet available in your language" (MT-4).
- Country and sub-region names come from the reference table (I-4): official name or short name depending on the context (I18N §12).

### 10.2 Number formatting

All displayed numbers come from formatting functions in `dia/i18n/` (percentage, interval, change in percentage points, year, count, date), following I18N §9.2 exactly: decimal comma and narrow non-breaking space before "%" in French, true minus sign, en dash in intervals, years never grouped, Western digits in Arabic ([APPROVED] I-3). The same functions feed cards, tables, chart tooltips, PNG and PDF (I18N §9.1).

### 10.3 Numbers inside Plotly charts

| Element | Technique |
|---|---|
| Tooltips | Text pre-formatted by DIA in Python and passed to the chart (Plotly only displays it) |
| Percentage axes | Values plotted as percentages; Plotly's `separators` set per language (`.` decimal for English/Arabic, `,` decimal for French) and the "%" suffix written according to I18N §9.2 (CV-14) |
| Year axes | Integer format without thousands separator |
| Annotations, titles, legends | From the translation files |

### 10.4 Checks

`scripts/check_translations.py` verifies, for each released language: 100% of keys present (MT-1), identical placeholders in every language (I18N §5), no empty strings, and every Markdown content file present. It runs as an automated test (§16) before any release.

### 10.5 Right-to-left (Arabic, V1.1; architecture in V1.0) [SPIKE SP-3]

Because Streamlit has no RTL mode (CV-7), DIA controls direction itself:

| # | Mechanism |
|---|---|
| R-1 | Each language declares its direction once (`dia/i18n/`), read by everything else (I18N RTL-A) |
| R-2 | One CSS layer, injected at the top of every run, sets `direction: rtl` and right alignment on Streamlit's main content containers when Arabic is active; it uses logical properties ("start"/"end") wherever DIA writes its own styling (I18N RTL-B) |
| R-3 | DIA's own HTML blocks (cards, callouts) carry `dir` and `lang` attributes |
| R-4 | Charts: legends, titles and annotation positions mirrored by the chart builders; **time axes stay left-to-right**; maps never mirrored ([APPROVED] U-12, I18N RTL-D/E) |
| R-5 | Arabic font: Noto Sans Arabic declared with a `unicodeRange` covering Arabic characters, so Latin characters keep Inter (CV-9) |
| R-6 | Built-in Streamlit texts that DIA cannot translate are listed and documented (I18N RTL-F) |

The spike SP-3 runs during V1.0 even though Arabic ships in V1.1, so that any blocker is known early. Its pass criteria and fallback are in §19.

---

## 11. Charts and maps

### 11.1 One DIA chart style

A single Plotly **template** in `dia/charts/` is generated from the UX tokens (UX §3, §5, §13): colours, fonts, grid colour, sizes, margins. Charts are displayed with Streamlit's chart theme turned **off** (`theme=None`), so that the figure looks the same on screen and in exported PNG/PDF (AP-8). Since Streamlit 1.67, `theme=None` no longer applies the app's fonts and backgrounds to the chart [VERIFIED — 2026 release notes], which is what DIA wants: the DIA template is the only source of chart styling.

### 11.2 Chart builders

One function per chart type used in PS: trend line with interval band, dot plot with intervals, dumbbell (women and men), age profile, sub-region dot strip, map. Each takes a small data table, the language and the options, and returns a figure. Builders enforce the UX rules automatically: women teal ● / men amber-dark ◆ with labels, no dashed lines, zero baseline for bars only, country palette in fixed order, at most 5 countries, accessible description (`alt` parameter of `st.plotly_chart`, available since 1.65.0 [VERIFIED]).

### 11.3 Map

| Element | Implementation |
|---|---|
| Base geometry | Plotly's built-in UN geodata, matched on ISO3 (`locationmode="ISO-3"`), downloaded by the user's browser from `cdn.plot.ly/un/` (CV-12) |
| Extent | Africa; Plotly 7 zooms to the plotted locations by default (`fitbounds="locations"`) [VERIFIED — Plotly v7 migration guide] |
| Classes | Fixed thresholds and the 6-step teal ramp (UX §14.2, [APPROVED] U-7) |
| Small island states (Cabo Verde, Comoros, Mauritius, São Tomé and Príncipe, Seychelles) | Circles at their location, same colour classes (PS §6.2) |
| Western Sahara | Neutral `no-data` grey, legend entry and tooltip "No estimate in the NCD-RisC dataset" — **without hatching** (CV-13, decision TA-3) |
| Data-availability flag (after PV-7) | Small icon at the country's location, explained in the legend; a dotted outline is not possible because Plotly map borders have only colour and width (CV-13). UX §14.1 updated in v1.1 |
| Boundary disclaimer | Under the map and inside the exported PNG (FR-EXP-08) |
| Selection | Click on a country (CV-11) + country selector |

### 11.4 Map fallback (if SP-4 fails)

If the built-in base map misses or misdraws a country (e.g. South Sudan, CV-12), DIA uses its own boundary file (GeoJSON) stored in the repository and passed to Plotly. This needs a boundary source with a clear licence and a documented disputed-areas treatment; it would be chosen and recorded at that moment. This fallback also removes the dependency on `cdn.plot.ly`.

### 11.5 Privacy note on the base map

Displaying the map makes the user's browser contact `cdn.plot.ly` to download the base geometry. This is a technical request with no personal data sent by DIA, but it is a third-party connection and is mentioned in the About the Data page (NFR-12). The map can also be configured to read the geometry from DIA's own `static/` folder later [FUTURE].

---

## 12. Styling and theming

### 12.1 Theme configuration (`.streamlit/config.toml`) [RECOMMENDATION]

Two themes since v1.1 [APPROVED 22 Dec 2026, UX CR-9]: colours are set in `[theme.light]` and `[theme.dark]`; fonts are common to both and set in `[theme]`.

| Streamlit setting | UX token | Light | Dark |
|---|---|---|---|
| `backgroundColor` | background | `#F4F7F5` | `#0C1C25` |
| `secondaryBackgroundColor` | surface | `#FFFFFF` | `#142D3A` |
| `textColor` | text-primary | `#142D3A` | `#F4F7F5` |
| `primaryColor` | accent for interactive elements | `#127A72` (teal-dark, passes 4.5:1, UX §3) | `#5CC7BC` |
| `linkColor` | link | `#127A72` | `#5CC7BC` |
| `borderColor` | border | `#E2E8F0` | `#2C4A57` |
| `font` | body | Inter, with fallbacks | same |
| `headingFont` | headings | Inter | same |
| `fontFaces` | — | Inter and Noto Sans Arabic files from `static/fonts/` | same |

**Behaviour (tested in the 22 Dec 2026 mockup, Streamlit 1.68.0).**
- On a first visit the app follows the light or dark preference of the visitor's device.
- The active theme is read with `st.context.theme.type`; Plotly figures and the CSS layer take their colours from the matching UX tokens.
- Streamlit has no Python function to change the theme. DIA's button stores the choice in the browser under Streamlit's own key, then reloads the page. This key is internal to Streamlit, so it is re-checked at every upgrade (§17.3). Fallback: Streamlit's own menu.
- Selections are kept through the reload by the page address (query parameters).

### 12.2 Fonts

Self-hosted files (CV-9), no external font service. In **exported** PNG and PDF:
- PDF: fpdf2 embeds two small files made from the same font (§13.4, v1.5).
- PNG (Kaleido): headless Chrome uses fonts installed on the machine; whether Inter is available or a fallback sans-serif is used is [SPIKE] SP-5. Using a fallback font in PNG would be acceptable and documented.

### 12.3 CSS layer rules

Some UX rules (spacing tokens, RTL, card styles) need small CSS additions. Rules:
- one CSS file in `dia/ui/`, injected once per run;
- only DIA's own classes or Streamlit's stable `st-key-…` classes (generated from widget keys [VERIFIED — st.tabs / st.plotly_chart docs]) are targeted where possible, because Streamlit's internal class names can change between versions;
- every CSS rule is re-checked when Streamlit is upgraded (§17.3).

---

## 13. Downloads and exports

### 13.1 Overview

| Download | Built by | When | Language |
|---|---|---|---|
| Contextual CSV + metadata | `dia/exports/tables.py` and `package.py` | On click | Codes and columns in English; names and metadata in active language ([APPROVED] I-6) |
| Global datasets (Download Center) | same | On click | same |
| Chart PNG | `dia/exports/images.py` (Kaleido for the chart; Pillow for the title, legend and source around it) | On click | Active language |
| PDF country profile (Should) | `dia/exports/profile_pdf.py` (fpdf2) | On click (PS §8) | FR/EN in V1.0, AR in V1.1 ([APPROVED] D-5) |

### 13.2 CSV files [APPROVED format, I-7]

Percentages with `_pct` columns (value × 100, up to 4 decimals), UTF-8 with BOM, comma separator, empty cells for missing values, file names in English ASCII (I18N §13). Each CSV comes with its metadata (source and full citation, definitions, sex-separation note, limitations, DIA version, data download date from the manifest) (PS §8.3).

**Licence gate** [APPROVED P-7]: a single setting in `dia/settings.py` turns CSV downloads on or off. NCD-RisC confirmed the right to redistribute on 22 Dec 2026 (academic, non-commercial use only), so it is on in V1.0, and every CSV carries the required attribution statement and the non-commercial notice. When it is off, the Download Center shows the link to the NCD-RisC download page instead (FR-DATA-07). Changing it is a one-line change, with no page modified.

### 13.3 PNG files [RECOMMENDATION — decision TA-5]

- Built server-side with Kaleido from the same figure as on screen, plus: white background, title, subtitle with sex/year/estimate type, legend, source line, boundary disclaimer for maps (FR-DL-04, UX §13.5).
- Generated only when the button is clicked (CV-16).
- One Chrome instance kept open for the session of the server (CV-15) to avoid a multi-second start for each image; the exact timing is measured in SP-5.
- Plotly's own "download as PNG" camera button in the chart toolbar is **hidden**, because an image taken with it would not contain the source line and disclaimer that FR-DL-04 requires.
- **Requirement on the machine:** Chrome or Chromium must be available. On your computer, an existing Chrome installation may be used; otherwise Kaleido can download one. Any such installation happens only with your approval at implementation time.

### 13.4 PDF country profile [RECOMMENDATION — decision TA-6]

- fpdf2, A4 portrait, fonts embedded, charts inserted as PNG images produced by Kaleido.
- Content and order defined in PS §6.3 (country profile). As built (v1.5): three pages; both indicators have their trend, because a file has no selector; the sub-region context shows prevalence; the NCD-RisC statement and the terms of use are at the bottom of every page.
- Year and estimate type: those of the country profile on screen. In the Download Center: 2022, age-standardised.
- Fonts: two small files (`static/fonts/Inter-*-pdf.ttf`, about 40 KB each), made once from the variable font by `scripts/make_pdf_fonts.py`. Making them for each PDF took about 20 s.
- Arabic (V1.1): text shaping enabled (`set_text_shaping`), which adds `uharfbuzz` to the requirements at that time (CV-17).
- Developed only after all Must requirements are complete (FR-DL-07, [APPROVED] Should).

---

## 14. Performance

| Target (NFR-09, Should) | Measure |
|---|---|
| First load < 5 s | Small CSV files; tables loaded once per server process (DA-1) |
| View update < 2 s | Only the visible sub-view runs (CV-3/CV-4); data queries on small in-memory tables; charts rebuilt only for the visible view |
| Code watching | `server.fileWatcherType = "none"`: on Windows, Streamlit's code watcher blocked the server for 2 to 5 s each time a visitor left or reloaded a page. It is turned on by hand while developing (v1.4) |
| Exports | Generated on click only (CV-16); Chrome kept open (CV-15); a spinner is shown during PDF generation |

Targets are confirmed with the first prototype, as Doc 1 planned. If a view is slow, `st.fragment` (re-runs only part of a page [VERIFIED — controlling-reruns docs]) is the first tool to consider.

---

## 15. Errors, logging, privacy and security

| # | Rule | Setting / mechanism |
|---|---|---|
| ES-1 | Users never see Python error traces | `client.showErrorDetails = "none"`; pages show a translated, friendly message (CV-20) |
| ES-2 | Developer-facing problems are logged in the terminal (missing translation key, export failure, data check failure) | Python `logging` |
| ES-3 | No usage statistics sent to Streamlit from DIA's server | `browser.gatherUsageStats = false` (NFR-12) |
| ES-4 | Public toolbar shows only viewer options | `client.toolbarMode = "viewer"` |
| ES-9 | Tables have no download button of their own, because its file would not contain the NCD-RisC attribution (AC-DATA-17, v1.4) | `client.disableDataExport = true` |
| ES-5 | No personal data collected, no accounts, no cookies set by DIA | NFR-12 |
| ES-6 | HTML is injected only from DIA's own files; any value inserted into DIA's HTML (e.g. a country name) is escaped | Security hygiene |
| ES-7 | No secrets are needed; `secrets.toml` is git-ignored anyway | §5.4 |
| ES-8 | Third-party connections are documented: the base map CDN (§11.5); in a hosted deployment, whatever the hosting platform records (to be documented then) | NFR-12 |

---

## 16. Testing strategy

Detailed acceptance criteria belong to ACCEPTANCE_CRITERIA.md (Doc 8). This section defines **the kinds of tests and where they run**.

| Level | What is tested | Tool | When |
|---|---|---|---|
| Data | V-1…V-12 on the real files; equality with raw values | pipeline checks (also run by pytest) | Every pipeline run |
| Methods | Every function of §8 on small hand-checked examples, including edge cases (equal values, touching intervals, missing treatment for ages 18–29) | pytest | Every change |
| Formatting | I18N §9.2 examples in EN/FR (AR in V1.1); years never grouped | pytest | Every change |
| Translations | `check_translations.py` (MT-1, placeholders) | pytest | Every change; blocking before release |
| App smoke tests | Each page × each released language opens without error; language change keeps selections; sex always stated | Streamlit AppTest (CV-19) | Before release |
| Exports | CSV columns, BOM, `_pct` values = 100 × stored value; PNG produced and contains title and source; PDF opens | pytest | Before release |
| Visual and manual | Contrast, mobile 375 px, map, RTL (V1.1), screen-reader spot check | Manual checklist (Doc 8) | Before release |

---

## 17. Environment, dependencies and reproducibility

### 17.1 Python and packages [RECOMMENDATION — decision TA-9]

- Python ≥ 3.11; your exact version is recorded in the README.
- `requirements.txt` lists **exact versions** (`package==x.y.z`) of: streamlit, pandas, plotly, kaleido, fpdf2 (uharfbuzz added in V1.1). Exact versions make every rebuild identical (NFR-10).
- `requirements-dev.txt` adds pytest.
- Versions are chosen at implementation start from those already installed on your machine where compatible, otherwise from §2.1. **No installation or upgrade happens without your approval.**

### 17.2 System requirement

Chrome or Chromium for PNG/PDF charts (CV-15). The README explains how to check for it and how Kaleido can download one.

### 17.3 Upgrades

Streamlit releases often (several versions in 2026). DIA upgrades deliberately, not automatically: read the release notes, run all tests, re-check the CSS layer (§12.3) and the spikes' scenarios.

---

## 18. Deployment

### 18.1 V1.0 [APPROVED D-4]

No online deployment is required by 27 December. V1.0 must run locally from a fresh clone plus the raw files, following the README.

### 18.2 Future deployment prerequisites [FUTURE]

| Prerequisite | Why |
|---|---|
| Licence confirmation (PV-6): done, 22 Dec 2026, non-commercial only | A hosted app needs the processed files in the repository, which is redistribution |
| `.gitignore` exceptions for the two processed files and the manifest only (FR-DATA-06): done, 22 Dec 2026 | Data access for the hosted app |
| Chrome/Chromium on the host | PNG/PDF export; on Streamlit Community Cloud this would go through `packages.txt` on Debian 11 (CV-21); whether a recent enough Chromium is available there is [PENDING VERIFICATION] |
| Hosting disclosure | Community Cloud hosts apps in the United States (CV-21); to be mentioned in About the Data (NFR-12) |

---

## 19. Spikes to run first in implementation

Each spike is a small throw-away test (≤ 1 hour), run after Doc 8 is approved and you authorise implementation. A failed spike triggers its fallback, not a redesign.

| ID | Question | Pass criterion | Fallback if it fails |
|---|---|---|---|
| SP-1 | Top navigation with 5 translated sections at 375 px and with RTL CSS | All 5 sections reachable on mobile; labels readable; no overlap | Sidebar navigation (UX §10.2, already approved) |
| SP-2 | First-run language detection and language switch | `st.context.locale` available on first run; switching EN↔FR keeps country, sex, year and sub-view | Default to English; keep selections in DIA's own session variables |
| SP-3 | RTL and page language | Arabic test page: main content right-aligned and mirrored; Latin and Arabic fonts correct; time axis left-to-right; page language attribute settable (also needed for French in V1.0) | RTL: wider CSS layer or limit RTL to DIA's own blocks and document gaps. `lang`: mark DIA blocks with `lang` and document the gap (NFR-06) |
| SP-4 | Map: geometry and click | All 54 states drawn (SSD, SDN checked); Western Sahara distinct; click returns the ISO3 code | Own GeoJSON (§11.4); selector-only navigation |
| SP-5 | PNG export | PNG with title, legend, source and disclaimer; fonts acceptable; time per image measured (target < 3 s after the first) | Fallback font; if Kaleido cannot run, PNG downloads move after the Musts and the issue is reported |
| SP-6 | Performance | First load < 5 s, view switch < 2 s on your machine | `st.fragment`, lighter charts |

---

## 20. Implementation plan towards V1.0 (~27 Dec 2026) [RECOMMENDATION — decision TA-11]

Order follows MoSCoW: every Must before any Should.

| Step | Content | Depends on |
|---|---|---|
| M0 | Environment check, `requirements.txt`, spikes SP-1…SP-6 | Your go-ahead |
| M1 | `schema.py`, pipeline, validation checks, processed files, tests | M0 |
| M2 | App skeleton: entry point, theme, fonts, translation lookup and formatting, navigation, language selector, data loading | M1 |
| M3 | Explore Africa (map, country profile, compare, sub-regions) and Overview (headline facts) | M2 |
| M4 | Trends & Demographics (trends, women and men, age groups) | M2 |
| M5 | About the Data, Download Center, contextual CSV (behind licence gate) and PNG | M3, M4 |
| M6 | Tests and acceptance checks (Doc 8), README | M5 |
| M7 | PDF country profile (Should) — only if M0–M6 are complete | M6 |

This is an ambitious schedule for about six days. If time runs short, the plan protects the Musts: M7 is the first item to move to after 27 December, followed by the shareable links (TA-10). Nothing in this plan is started before Doc 8 is validated and you give the go-ahead.

---

## 21. Technical risks

| # | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| TR-1 | RTL in Streamlit is incomplete or flickers | Medium | High for V1.1 | SP-3 early; controlled CSS layer; documented gaps |
| TR-2 | Map click fields differ from expectations | Medium | Low (selector remains) | SP-4 |
| TR-3 | Built-in base map misdraws a country | Low–medium | Medium | SP-4; own GeoJSON fallback |
| TR-4 | Kaleido/Chrome unavailable or slow | Medium | Medium (PNG is Must) | SP-5; Chrome check in README |
| TR-5 | A Streamlit upgrade breaks the CSS layer | Medium over time | Medium | Exact versions; deliberate upgrades (§17.3) |
| TR-6 | Base map CDN unreachable (offline use) | Low | Medium | Fallback geometry file (§11.4) |
| TR-7 | Schedule pressure | High | High | Must-first order; PDF and shareable links movable (§20) |
| TR-8 | ~~Licence answer delayed~~ Closed 22 Dec 2026: answer received | — | — | Licence gate (§13.2) kept as a safety switch |

---

## 22. Divergences from validated documents

| # | Document | What it says | What this document finds | Proposed handling |
|---|---|---|---|---|
| DV-1 | PS P-6 [APPROVED] | Segmented control chosen because tabs compute hidden content | Tabs can now run lazily (CV-3) | Keep segmented control, with the reason updated; or switch to tabs (decision TA-4). Either way, PS text is updated |
| DV-2 | UX U-7 [APPROVED] | No-data areas in grey **with hatching** | Plotly choropleth cannot hatch (CV-13) | Grey + legend + tooltip, no hatch (decision TA-3); UX §3.4 and §14.2 notes updated |
| DV-3 | I18N §4 | Provisional folder `app/i18n/` | Final layout puts content in `i18n/` at the root and code in `dia/i18n/` (§5.2) | I18N §4 updated to point here (that section explicitly deferred to this document) |
| DV-4 | DD §14.2 | Processed tables' file format not fixed | CSV + manifest proposed (TA-7) | DD §14.2 unchanged; format recorded here |
| DV-5 | PS §2.5, FR-GEN-09 | Shareable links "feasibility pending" | Feasible natively (CV-5) | Decision TA-10 on priority |

**Applied 21 Dec 2026** after approval of TA-3, TA-4 and TA-8: PAGE_SPECIFICATIONS.md v1.1 (DV-1), UX_UI_GUIDELINES.md v1.1 (DV-2, plus the data-availability flag drawn as an icon), I18N_GUIDELINES.md v1.1 (DV-3). No other content of those documents changed.

---

## 23. Decisions (all approved 21 Dec 2026)

| ID | Decision | Status and choice |
|---|---|---|
| TA-1 | Chart library | **[APPROVED 21 Dec 2026]** **Plotly for all charts and the map** (not ECharts, which cannot draw DIA's map) |
| TA-2 | Map base geometry | **[APPROVED 21 Dec 2026]** **Plotly's built-in UN geodata** in V1.0, checked by SP-4; own GeoJSON only as fallback |
| TA-3 | "No estimate" areas (Western Sahara) | **[APPROVED 21 Dec 2026]** **Neutral grey + legend entry + tooltip, without hatching** (hatching impossible in Plotly maps) |
| TA-4 | Sub-view switcher | **[APPROVED 21 Dec 2026]** **Keep the segmented control** (already approved, compact, works on mobile); reason updated |
| TA-5 | PNG export | **[APPROVED 21 Dec 2026]** **Server-side with Kaleido (needs Chrome)**, generated on click; Plotly's camera button hidden |
| TA-6 | PDF library | **[APPROVED 21 Dec 2026]** **fpdf2** |
| TA-7 | Processed file format | **[APPROVED 21 Dec 2026]** **CSV + JSON build manifest** |
| TA-8 | Repository structure | **[APPROVED 21 Dec 2026]** **As in §5.1** (entry point at the root, `dia/` package, `i18n/` content folder) |
| TA-9 | Dependency versions | **[APPROVED 21 Dec 2026]** **Exact versions in `requirements.txt`**, Python ≥ 3.11, nothing installed without your approval |
| TA-10 | Shareable links (FR-GEN-09, Could) | **[APPROVED 21 Dec 2026]** **Implement only after all Musts**, using native URL binding |
| TA-11 | Implementation order | **[APPROVED 21 Dec 2026]** **M0–M7 as in §20**, spikes first, PDF last |

---

## 24. Traceability

| Earlier item | Where implemented here |
|---|---|
| FR-DATA-01…07 | §5.4, §6, §13.2 |
| FR-GEN-09 | CV-5, TA-10 |
| FR-GEN-10/11 | §8 guards, §11.2, §16 |
| FR-EXP map, FR-EXP-08 | §11.3 |
| FR-DL-04 | §13.3 |
| FR-DL-07 | §13.4 |
| FR-I18N-01…07, NFR-08 | §9.1, §10 |
| NFR-02 | §6.3 |
| NFR-06 | CV-8, §12, SP-3 |
| NFR-09 | §14, SP-6 |
| NFR-10 | §6.5, §17 |
| NFR-11 | §1, §5 |
| NFR-12 | §11.5, §15 |
| NFR-14 | AP-1, §3.2 |
| DD §14 | §6 |
| METHODOLOGY §4.2, §7–10 | §6.2, §8 |
| UX tokens, U-7, U-12 | §11, §12, DV-2 |
| PS P-6, P-7 | CV-3, §9.2, §13.2 |
| I18N LS-3, RTL-A…F, §9 | CV-6, §10 |

---

## 25. References (consulted 20–21 Dec 2026)

- Streamlit documentation: [st.navigation](https://docs.streamlit.io/develop/api-reference/navigation/st.navigation), [st.columns](https://docs.streamlit.io/develop/api-reference/layout/st.columns), [st.tabs](https://docs.streamlit.io/develop/api-reference/layout/st.tabs), [st.segmented_control](https://docs.streamlit.io/develop/api-reference/widgets/st.segmented_control), [st.context](https://docs.streamlit.io/develop/api-reference/caching-and-state/st.context), [st.plotly_chart](https://docs.streamlit.io/develop/api-reference/charts/st.plotly_chart), [st.download_button](https://docs.streamlit.io/develop/api-reference/widgets/st.download_button), [Controlling reruns](https://docs.streamlit.io/develop/concepts/architecture/controlling-reruns), [Customize fonts](https://docs.streamlit.io/develop/concepts/configuration/theming-customize-fonts), [config.toml](https://docs.streamlit.io/develop/api-reference/configuration/config.toml), [Choosing and using charts](https://docs.streamlit.io/develop/concepts/design/charts), [st.echarts_chart](https://docs.streamlit.io/develop/api-reference/charts/st.echarts_chart), [App testing — beyond the basics](https://docs.streamlit.io/develop/concepts/app-testing/beyond-the-basics), [2026 release notes](https://docs.streamlit.io/develop/quick-reference/release-notes/2026), [Community Cloud app dependencies](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies), [Community Cloud status and limitations](https://docs.streamlit.io/deploy/streamlit-community-cloud/status).
- Streamlit source code, tag 1.68.0: `frontend/lib/package.json` (bundled plotly.js version).
- Plotly: [Static image export](https://plotly.com/python/static-image-export/), [Changes in version 7](https://plotly.com/python/v7-migration/), [Choropleth reference](https://plotly.com/python/reference/choropleth/), [Configuration options (JavaScript)](https://plotly.com/javascript/configuration-options/), [Improved map accuracy with UN geodata](https://plotly.com/blog/improved-map-accuracy-plotlyjs-un-geodata/); plotly.js source v4.3.0 `src/plot_api/plot_config.js` (`topojsonURL`); plotly.py source v7.2.0 (`_plotlyjs_version.py`).
- [Kaleido on PyPI](https://pypi.org/project/kaleido/); [fpdf2 — Unicode and text shaping](https://py-pdf.github.io/fpdf2/Unicode.html); PyPI metadata for streamlit, plotly, kaleido, pandas, fpdf2, uharfbuzz (21 Dec 2026).
- Community reports (not official): [Streamlit forum — choropleth selection](https://discuss.streamlit.io/t/interactive-maps/82782); [Streamlit forum — RTL by CSS](https://discuss.streamlit.io/t/how-to-define-as-default-the-direction-rtl/61319); [Plotly forum — South Sudan missing](https://community.plotly.com/t/south-sudan-not-appearing-in-choropleth-map/95342); [Plotly forum — no pattern fill on choropleth](https://community.plotly.com/t/interactive-choropleth-map-with-pattern-fills-in-plotly-possible/95738).

---

*End of TECHNICAL_ARCHITECTURE.md v1.5 — v1.0 validated 21 Dec 2026; v1.1 dark theme and v1.2 licence confirmation, 22 Dec 2026; v1.3 names of the export modules and v1.4 two server settings and v1.5 PDF country profile, 24 Dec 2026.*

# ACCEPTANCE_CRITERIA.md — Diabetes Insights Africa (DIA)

| Field | Value |
|---|---|
| Document | 8 of 8 — Acceptance Criteria |
| Version | 1.3 (v1.0 validated 21 Dec 2026 — decisions AC-D1 to AC-D6 approved; v1.1 = answers from NCD-RisC, v1.2 = light/dark preference in AC-SEC-01, 22 Dec 2026; v1.3 = map colours in AC-A11Y-02, 24 Dec 2026) |
| Date | 2026-12-21 |
| Owner | Stay (project owner) |
| Status | **Validated by the project owner on 21 Dec 2026** |
| Depends on | PROJECT_REQUIREMENTS.md v1.0, DATA_DICTIONARY.md v1.1, METHODOLOGY.md v1.1, UX_UI_GUIDELINES.md v1.1, PAGE_SPECIFICATIONS.md v1.1, I18N_GUIDELINES.md v1.2, TECHNICAL_ARCHITECTURE.md v1.0 |

---

## 0. How to read this document

### 0.1 Purpose

The seven previous documents say what DIA must be. This document says **how we will know that it is**. It turns every requirement into one or more **acceptance criteria**: a precise check, a method, a pass threshold and the release it applies to. When every applicable criterion passes, the release is accepted.

It is written **before** any code so that "done" is defined in advance and cannot drift to match whatever gets built. Nothing described here has been implemented or tested yet.

### 0.2 Labels

Same labels as the previous documents: **[APPROVED]**, **[RECOMMENDATION]**, **[PENDING VERIFICATION]**, **[FUTURE]**.

### 0.3 Anatomy of a criterion

| Column | Meaning |
|---|---|
| **ID** | `AC-<AREA>-nn`, e.g. `AC-DATA-03` |
| **Covers** | The requirement(s) it checks (Doc 1 IDs, or rule IDs from other documents) |
| **Criterion** | What must be true, phrased so that it is either true or false |
| **Method** | How it is checked (§0.4) |
| **Pass threshold** | The exact condition for "pass" |
| **Rel.** | Release: `1.0`, `1.1` (Arabic), or `1.0+` (from 1.0 onwards, re-checked in 1.1 for Arabic) |
| **Pri.** | Priority inherited from the requirement: **M** Must, **S** Should, **C** Could |

A small number of criteria are marked **🔒 integrity**: they protect scientific honesty and can never be waived (§1.3).

### 0.4 Test methods

| Code | Method | Who / what | Evidence kept |
|---|---|---|---|
| **AUTO** | Automated test (pytest, Streamlit AppTest, pipeline checks) | Runs in one command | Test output |
| **DATA** | Pipeline validation check (V-1…V-12) | Runs at every pipeline build | `build_manifest.json` |
| **MAN** | Manual check following a checklist in §4 | Project owner | Ticked checklist, screenshots when useful |
| **REV** | Human text review (wording, translation) | Owner for EN/FR; Arabic reviewer for AR | Signed review note |
| **USER** | Test with people who have not used DIA | Owner runs the session | Anonymous timings and notes (§5) |
| **INDEP** | Independent recomputation by a different route (spreadsheet or a separate notebook reading the **raw** files) | Owner | Spreadsheet/notebook + comparison table |

**Why INDEP?** An automated test written by the same person, with the same logic as the code, can share the same mistake. For the few numbers that DIA computes itself (headline facts, medians, differences), a second, independent calculation from the raw NCD-RisC file is the strongest proof that they are right.

### 0.5 Verdicts

| Verdict | Meaning |
|---|---|
| **Pass** | Threshold met; evidence recorded |
| **Fail** | Threshold not met; a defect is opened (§6) |
| **N/A** | Not applicable to this release (e.g. Arabic criteria in V1.0) |
| **Deferred** | A Should/Could item moved to a later release, with the owner's written approval |
| **Waived** | A Must item accepted with a documented limitation, with the owner's written approval; impossible for 🔒 integrity criteria |

---

## 1. Release acceptance rules

### 1.1 V1.0 (target ~27 Dec 2026) [APPROVED 21 Dec 2026 — decision AC-D1]

V1.0 is accepted when **all** of the following are true:

1. Every **Must** criterion with Rel. `1.0` or `1.0+` is **Pass** or, exceptionally, **Waived** (§1.3).
2. Every 🔒 integrity criterion is **Pass**.
3. Every **Should** criterion is **Pass** or **Deferred**, and every deferred item is listed in the release notes.
4. No open **Blocker** or **Major** defect (§6).
5. The acceptance record (§7) is complete and signed by the project owner.

### 1.2 V1.1 (Arabic)

V1.1 is accepted when the V1.0 rules still hold, every criterion with Rel. `1.1` passes, and the Arabic reviewer has signed the Arabic review (AC-I18N-14, D-6).

### 1.3 Waivers

A Must criterion may be waived only when **all** of these are true: (a) the cause is a documented limitation of a tool (typically Streamlit, as NFR-06 anticipates), not missing work; (b) the limitation and its effect on users are written in the acceptance record and, where users are affected, in About the Data; (c) the owner approves it in writing. **🔒 integrity criteria can never be waived**: if one fails, the release does not ship.

### 1.4 Re-testing

After a fix, the failed criterion and the criteria of the same area are re-run. Automated tests (AUTO, DATA) are always re-run in full before signing the acceptance record, since they take little time.

---

## 2. Test conditions

### 2.1 Environment [APPROVED 21 Dec 2026 — decision AC-D3]

| Item | V1.0 condition |
|---|---|
| Installation | Fresh clone of the repository + raw files placed in `data/raw/` + environment created from `requirements.txt` (exact versions, TECHNICAL_ARCHITECTURE §17) |
| Machine | Your Windows computer (the reference machine) |
| Browsers | Google Chrome (reference) and Microsoft Edge on Windows; Firefox if available |
| Widths | 1280 px (desktop), 768 px (tablet), 375 px (mobile), using the browser's device-emulation mode; plus one real mobile phone if available |
| Languages | English and French (V1.0); Arabic (V1.1) |
| Data | Raw files downloaded on 18 Dec 2026 whose SHA-256 match DD §1.3 |

### 2.2 Reference data for checks

Expected values are **never typed from memory**. They are read from the raw NCD-RisC files (opened directly, e.g. in Excel) or computed independently (INDEP). This document contains no expected numbers on purpose: the only valid source of an expected value is the raw file.

### 2.3 Numerical conventions used by the checks [APPROVED 21 Dec 2026 — decision AC-D2]

These conventions are needed to decide pass/fail exactly. They are not defined precisely in the earlier documents, so they are proposed here.

| # | Convention | Why |
|---|---|---|
| NC-1 | **Displayed percentage** = stored proportion × 100, rounded to 1 decimal, **half away from zero** (e.g. 12.35 → 12.4). The rounding is done on the exact decimal value, not with Python's default `round()` (which rounds halves to the even digit and can be affected by binary floating-point) | Gives a single, predictable expected value for every check |
| NC-2 | Interval bounds are rounded the same way | Consistency |
| NC-3 | **Differences** (percentage points) are computed from the **unrounded** stored values, then rounded by NC-1. A displayed difference can therefore differ by 0.1 from the difference of the two displayed values; About the Data explains this in one sentence | Avoids accumulating rounding errors |
| NC-4 | **Interval overlap** uses closed intervals on unrounded values: A and B overlap if `lower_A ≤ upper_B` and `lower_B ≤ upper_A`. Touching intervals count as **overlapping** | Conservative: DIA never claims non-overlap on a borderline case |
| NC-5 | "Higher" (e.g. HF-4: 2022 > 1990) uses strict comparison on unrounded values | Equal values are not "higher" |
| NC-6 | Medians: with an even number of countries, the median is the mean of the two middle values (standard definition); with 54 countries this always applies | Standard, matches spreadsheet functions |
| NC-7 | CSV `_pct` columns = stored proportion × 100, **not rounded beyond 4 decimals** ([APPROVED] I-7), using NC-1's rule at the 4th decimal | Matches the approved export format |

---

## 3. Acceptance criteria

### 3.1 Data pipeline and data integrity (AC-DATA)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-DATA-01 🔒 | FR-DATA-01, AP-2 | Raw files are unchanged by the whole project | AUTO + MAN | SHA-256 of the 3 raw files after a full pipeline run and after using the app = DD §1.3 values; no file added, renamed or extracted in `data/raw/` | 1.0+ | M |
| AC-DATA-02 | V-1 | Pipeline refuses modified inputs | AUTO | A test with a deliberately altered copy of a raw file (in a temporary test folder, never in `data/raw/`) makes the pipeline stop before writing anything | 1.0+ | M |
| AC-DATA-03 | V-2 | Raw column names checked | DATA | 11 expected names per file; any difference stops the pipeline | 1.0+ | M |
| AC-DATA-04 | V-3, FR-DATA-03, SC-1 | Coverage | DATA | 54 distinct ISO3 codes in each processed table, identical to the reference table | 1.0+ | M |
| AC-DATA-05 | V-4, V-5 | Years and sexes | DATA | Years 1990–2022 (33 values); sexes exactly `women`, `men` | 1.0+ | M |
| AC-DATA-06 | V-6, V-7 | Row counts | DATA | `country_estimates` = 7,128 rows; `age_specific_estimates` = 53,460 rows | 1.0+ | M |
| AC-DATA-07 | V-8 | No duplicates | DATA | 0 duplicate keys (iso3, sex, year, estimate_type / age_group) | 1.0+ | M |
| AC-DATA-08 | V-9, V-10 | Ranges and interval order | DATA | All non-missing values in [0, 1]; lower ≤ estimate ≤ upper for every non-missing triple | 1.0+ | M |
| AC-DATA-09 | V-11, FR-GEN-07 | Missing values only where structural | DATA | Missing values only in treatment columns for age groups 18-19, 20-24, 25-29 | 1.0+ | M |
| AC-DATA-10 🔒 | V-12, FR-DATA-05, SC-2 | Processed values equal raw values | DATA | **0 mismatches** over every processed value (exact equality) | 1.0+ | M |
| AC-DATA-11 🔒 | DD §14.3 | Preparation never fills, interpolates, smooths, rounds or combines | AUTO + MAN | No such operation in pipeline code (code review); AC-DATA-10 passes | 1.0+ | M |
| AC-DATA-12 | FR-DATA-02, NFR-10 | Pipeline is re-runnable and deterministic | AUTO | Two consecutive runs produce byte-identical processed CSV files (manifest timestamps excepted) | 1.0+ | M |
| AC-DATA-13 | NFR-02, TA §6.3 | Build manifest complete | AUTO | Manifest contains file names, sizes, SHA-256, download date, build date, Python and pandas versions, row counts, result of V-1…V-12, DIA version | 1.0+ | M |
| AC-DATA-14 | FR-DATA-04 | App reads only processed data | AUTO + MAN | No reference to `data/raw` in `streamlit_app.py`, `app_pages/` or `dia/` (code search); app runs with `data/raw/` temporarily emptied (test copy of the repository) | 1.0+ | M |
| AC-DATA-15 | DA-2 | Missing processed files handled | AUTO (AppTest) | With processed files absent, every page shows the translated "data not prepared" message and no traceback | 1.0+ | M |
| AC-DATA-16 | FR-DATA-06 | Git exclusions | MAN | `git status` / `git check-ignore`: all of `data/raw/` ignored; `data/processed/` ignored except files listed individually; exceptions only for the two processed tables and the manifest (PV-6 resolved 22 Dec 2026) | 1.0+ | M |
| AC-DATA-17 🔒 | FR-DATA-07, P-7 | Data terms and licence gate | AUTO + MAN | Right confirmed 22 Dec 2026, non-commercial only: the NCD-RisC attribution statement (exact text) and "non-commercial use only" are in the README, `data/README.md`, the manifest, the app and every data download. With the gate off: no DIA CSV can be downloaded anywhere in the app and the Download Center shows the NCD-RisC link instead | 1.0+ | M |
| AC-DATA-18 | Reference table (DD §6.3, I-4) | Reference table valid | AUTO | 54 rows, unique ISO3, M49 codes and keys consistent with DD §6.2 (6/16/9/18/5), all name columns non-empty for released languages (MT-5) | 1.0+ | M |

### 3.2 Scientific integrity and methods (AC-SCI)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-SCI-01 🔒 | FR-GEN-10 | No combined women + men value anywhere | AUTO + MAN | Methods guard raises an error on any attempt to combine sexes (test); manual review of every view, export and headline fact: 0 combined values | 1.0+ | M |
| AC-SCI-02 🔒 | FR-GEN-11, OVR-02 | Sex stated everywhere | MAN (checklist §4.1, §4.3) | 100% of numbers, charts, maps, headline facts and downloads state "Women" or "Men" | 1.0+ | M |
| AC-SCI-03 | FR-GEN-05, SC-3 | Context stated in every view | MAN (§4.1) | 100% of views state indicator, estimate type, sex, age range, year/period and source (context bar or chart text) | 1.0+ | M |
| AC-SCI-04 | FR-GEN-06, NFR-03, SC-4 | Uncertainty shown | MAN (§4.1) | Every displayed estimate has its 95% interval visible or one interaction away; every comparison chart shows intervals: 100% | 1.0+ | M |
| AC-SCI-05 🔒 | NFR-01, SC-11, METH §14.1 | No causal, diagnostic or individual-risk claim | REV + AUTO | Forbidden-term search (I18N §6.4) on translation files, Markdown content, README and metadata: 0 hits; full read-through by the owner: 0 causal or diagnostic sentences | 1.0+ | M |
| AC-SCI-06 🔒 | METH §7.5 | Interval wording factual only | AUTO + REV | Generated comparison sentences use only the approved "overlap / do not overlap" patterns; the words "significant", "statistically", "clearly", "proven" (and FR equivalents) never appear | 1.0+ | M |
| AC-SCI-07 | METH §7.2 | No relative change | REV + AUTO | No "%" change between two estimates appears; changes are only in percentage points | 1.0+ | M |
| AC-SCI-08 | METH §7.1, NC-1, NC-3 | Displayed values correct | MAN + INDEP | Spot check of **12** displayed values chosen to cover edge cases (see §4.6) against the raw files: 12/12 equal after NC-1 rounding | 1.0+ | M |
| AC-SCI-09 | HF-2, HF-3, NC-6 | Headline medians correct | INDEP | Median, minimum and maximum (and the countries holding min/max) for women and for men in 2022 recomputed independently from the raw file: exact match | 1.0+ | M |
| AC-SCI-10 | HF-4, NC-4, NC-5 | HF-4 count correct | INDEP | Count of countries with 2022 > 1990 and non-overlapping intervals, for women and men, recomputed independently: exact match | 1.0+ | M |
| AC-SCI-11 | METH §7.5, NC-4 | Overlap function correct on edge cases | AUTO | Tests pass for: clearly separate, partly overlapping, nested, touching (= overlap), identical intervals | 1.0+ | M |
| AC-SCI-12 | FR-EXP-06, D-3, METH §9 | Sub-region summaries correct and correctly labelled | INDEP + MAN | Median/min/max/count for each of the 5 sub-regions × 2 sexes for one year recomputed independently: exact match; every label says "median of country estimates" (or translation), never "prevalence of the sub-region" | 1.0+ | M |
| AC-SCI-13 | FR-EXP-06 (a)–(e) | Sub-region interpretation rules | REV | Equal-weight note visible wherever medians are compared; no sentence implies a sub-region is "more affected" because of its number of countries; no weighted regional prevalence | 1.0+ | M |
| AC-SCI-14 | FR-IND-03, METH §6.2 | Age-standardised by default | AUTO (AppTest) + MAN | Default estimate type = age-standardised in every view; crude is available with its explanation | 1.0+ | M |
| AC-SCI-15 | FR-IND-04, METH L-10 | Age ranges with indicators | MAN | Prevalence always labelled 18+, treatment always 30+; no calculation combines the two indicators | 1.0+ | M |
| AC-SCI-16 | FR-IND-06, L-5 | No absent indicator shown or implied | REV | No mention of diagnosis rate, control, complications, mortality, cost or type 1/type 2 split as DIA data | 1.0+ | M |
| AC-SCI-17 | T-6, L-9 | 2022 never "current" | AUTO + REV | No "current", "today", "now", "actuel", "aujourd'hui" referring to 2022 | 1.0+ | M |
| AC-SCI-18 | FR-GEN-07 | Missing values never shown as zero or blank | MAN | Treatment for ages 18–29 shown as "Treatment is estimated only for people aged 30 and over" (UX §15); no zero, no gap filled | 1.0+ | M |
| AC-SCI-19 | METH §8.2, PV-7 | Data-availability flag only when confirmed | MAN | While PV-7 is unconfirmed: flag not displayed anywhere. After confirmation: flag shown for exactly the confirmed list, with its legend | 1.0+ | M |
| AC-SCI-20 | FR-EXP-07, METH §8.3 | Rankings | MAN | Rankings are for one sex, show intervals, and carry the warning that overlapping intervals do not support a firm ranking | 1.0+ | M |
| AC-SCI-21 | METH T-4, T-5, T-6 | Trend wording | REV | No interpretation of short-term turns, no link to policies or events, no projection beyond 2022 | 1.0+ | M |

### 3.3 Global behaviour and navigation (AC-GEN)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-GEN-01 | FR-GEN-01, PS §1 | Five sections, in the approved order and names | AUTO (AppTest) | Overview, Explore Africa, Trends & Demographics, Download Center, About the Data — each opens without error in every released language | 1.0+ | M |
| AC-GEN-02 | FR-GEN-02, UX §10 | Navigation always reachable | MAN | At 1280, 768 and 375 px, every section is reachable in at most one tap/click from any page (SP-1 outcome applied) | 1.0+ | M |
| AC-GEN-03 | FR-GEN-03 | Minor interactions stay in the section | MAN | Changing country, year, indicator, sex or sub-region never moves the user to another section | 1.0+ | M |
| AC-GEN-04 | FR-GEN-04, FR-I18N-06, PS §2.4 | Selections preserved | AUTO (AppTest) + MAN | Language: always preserved (Must). Country, year, indicator, estimate type, sex, comparison list: preserved when changing section (Should) | 1.0+ | M / S |
| AC-GEN-05 | PS §2.2 | Context bar | MAN | Present under each section title with the active selections; updates immediately | 1.0+ | M |
| AC-GEN-06 | FR-GEN-08, PS §2.3 | Disclaimer and footer | MAN | Footer on every page with disclaimer, short citation, links, DIA version and data release | 1.0+ | M |
| AC-GEN-07 | FR-EXP-08 | Boundary disclaimer | MAN | Visible under every map and inside every exported map PNG | 1.0+ | M |
| AC-GEN-08 | FR-GEN-09, TA-10 | Shareable link | MAN | Opening a copied URL in a new browser reproduces section, language, country, sex, year, sub-view | 1.0+ | C |
| AC-GEN-09 | UX §15 | Empty, loading and error states | MAN | The six states of UX §15 appear as specified, translated, never in red, no traceback | 1.0+ | M |
| AC-GEN-10 | UX §2.2 | Sensible defaults | AUTO (AppTest) | First screen of each section shows 2022, age-standardised, women ([APPROVED] P-1), prevalence 18+ | 1.0+ | M |

### 3.4 Overview (AC-OVR)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-OVR-01 | FR-OVR-01 | Purpose and disclaimer | MAN | Introduction of ≤ 3 sentences + disclaimer visible without scrolling at 1280 px | 1.0+ | M |
| AC-OVR-02 | FR-OVR-02, HF-1…HF-4 | Headline facts | MAN + INDEP | 4 cards exactly as PS §5.1; each states indicator, sex, estimate type, year, source; values pass AC-SCI-09/10 | 1.0+ | M |
| AC-OVR-03 | PS §5.1 | Labels of medians | REV | Every median card says "median of country estimates"; never "prevalence in Africa" | 1.0+ | M |
| AC-OVR-04 | FR-OVR-03 | Entry points | AUTO + MAN | Three entry points lead to Explore Africa (country selector ready), Trends & Demographics and Download Center | 1.0+ | M |
| AC-OVR-05 | FR-OVR-04 | Coverage summary | MAN | Coverage stated (HF-1) and consistent with About the Data | 1.0+ | S |
| AC-OVR-06 | P-3 | No map on Overview | MAN | No map in V1.0 Overview (decision to be reviewed at final rendering, as approved) | 1.0 | M |

### 3.5 Explore Africa (AC-EXP)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-EXP-01 | FR-EXP-01 | Map content | MAN | 54 states coloured for the selected indicator, year and one sex; Women/Men selector visible; title and legend state the sex | 1.0+ | M |
| AC-EXP-02 | U-7, UX §14.2 | Map classes | AUTO + MAN | 6 teal classes with the documented fixed thresholds, identical across years; legend shows the thresholds and unit | 1.0+ | M |
| AC-EXP-03 | U-7 (v1.1), TA-3 | Western Sahara | MAN | Neutral `no-data` grey, own legend entry, tooltip "No estimate in the NCD-RisC dataset"; never in a teal class | 1.0+ | M |
| AC-EXP-04 | PS §6.2 | Small island states | MAN | Cabo Verde, Comoros, Mauritius, São Tomé and Príncipe, Seychelles visible as circles with their class colour | 1.0+ | M |
| AC-EXP-05 | SP-4, TA-2 | Map geometry | MAN | All 54 states drawn (South Sudan and Sudan checked individually); map not mirrored in any language | 1.0+ | M |
| AC-EXP-06 | FR-EXP-02 | Selecting a country | MAN | Country profile opens within the section from (a) the selector/search and (b) a map click if SP-4 passed | 1.0+ | M (a), S (b) |
| AC-EXP-07 | U-10 | Accessible companion list | MAN | Sortable list next to the map with country, sub-region, value, interval, sex, year, estimate type (and flag after PV-7); keyboard-usable; shown before the map on mobile (U-10) | 1.0+ | M |
| AC-EXP-08 | FR-EXP-03 | Country profile | MAN | Separately for women and men: latest estimates with intervals; 1990–2022 trend; crude vs age-standardised; sub-region context; no combined value | 1.0+ | M |
| AC-EXP-09 | FR-EXP-04 | Compare up to 5 countries | AUTO + MAN | 5 countries can be compared; adding a 6th shows the UX §15 limit message; colours follow the fixed country palette order (U-2b) | 1.0+ | M |
| AC-EXP-10 | FR-EXP-05, D-2 | Sub-region filter | AUTO | Filtering by each M49 sub-region returns exactly its countries (6/16/9/18/5) | 1.0+ | M |
| AC-EXP-11 | I-5 | Sub-region labels | MAN | English shows "Central Africa", with the M49 name "Middle Africa" stated in About the Data and downloads | 1.0+ | M |
| AC-EXP-12 | FR-EXP-06, P-4 | Sub-regions view | MAN | Median, min, max and count per sub-region, for one sex; every country shown as a point; equal-weight note | 1.0+ | M |

### 3.6 Trends & Demographics (AC-TRD)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-TRD-01 | FR-TRD-01, T-1 | Time series with bands | MAN | 1990–2022 series for a country, a set (≤ 5) and a sub-region (median of country estimates per year + all country lines, P-4), each with its 95% band where it is an estimate | 1.0+ | M |
| AC-TRD-02 | FR-TRD-02, P-5 | Women and men | MAN | Two distinct series (dumbbell and trend), teal ● women, amber-dark ◆ men, labelled; no combined series | 1.0+ | M |
| AC-TRD-03 | FR-TRD-03, FR-IND-05 | Age groups | MAN | 15 age groups in correct order for a country and year; treatment absent for 18–29 with the explanatory note | 1.0+ | S |
| AC-TRD-04 | FR-TRD-04, T-2, NC-3 | Change between two years | MAN + INDEP | Default 1990 vs 2022 in percentage points; 3 sample changes recomputed independently: exact match; interval-overlap sentence present | 1.0+ | S |
| AC-TRD-05 | FR-TRD-05, UX §2.2 | How to read each chart | MAN | A "How to read this chart" expander under every chart, in plain language | 1.0+ | M |
| AC-TRD-06 | METH T-7, §12.1 | Cross-country trend comparisons use age-standardised | AUTO + MAN | When several countries or a sub-region are shown, the comparison uses age-standardised estimates by default; if crude is selected, a note states that crude values are not comparable between countries (METH §12.1) | 1.0+ | M |
| AC-TRD-07 | U-12 | Time axis direction | MAN | 1990 on the left, 2022 on the right in every language (including Arabic in V1.1) | 1.0+ | M |

### 3.7 Downloads (AC-DL)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-DL-01 | FR-DL-01 | Global datasets | AUTO + MAN | When the licence gate is open: both processed tables + reference table downloadable. While closed: AC-DATA-17 applies | 1.0+ | M |
| AC-DL-02 | FR-DL-02 | Contextual CSV | AUTO | When the gate is open: each contextual CSV contains exactly the rows of the current view (filters respected) | 1.0+ | M |
| AC-DL-03 | I-7, NC-7 | CSV format | AUTO | UTF-8 **with BOM**; comma separator; `_pct` columns = stored value × 100 (≤ 4 decimals); empty cell for missing; English ASCII file name with ISO date | 1.0+ | M |
| AC-DL-04 | I-6 | CSV language rules | AUTO | Column names and codes identical in every language; country-name column in the active language + ISO3 | 1.0+ | M |
| AC-DL-05 | FR-DL-03, FR-DL-05, NFR-13, AC-9 | Metadata | AUTO + MAN | Every data download comes with plain-text metadata containing: full citation, NCD-RisC attribution statement (exact text), non-commercial notice, definitions, age ranges, estimate type, units (%), period, data download date and SHA-256 source (from manifest), DIA version, missing-value convention, limitations, sex-separation note | 1.0+ | M |
| AC-DL-06 | FR-DL-04, UX §13.5, TA-5 | Chart PNG | MAN | For one chart of each type and the map: the PNG, opened outside DIA, shows title, subtitle (sex, year, estimate type), axis labels with units, legend, source line (and boundary disclaimer for maps), on a white background | 1.0+ | M |
| AC-DL-07 | TA-5 | PNG on demand | AUTO + MAN | Images are generated only after a click; Plotly's own camera button is not shown | 1.0+ | M |
| AC-DL-08 | FR-DL-06, I-6 | Download language | MAN | PNG, metadata and PDF in the active language; CSV per AC-DL-04 | 1.0+ | S |
| AC-DL-09 | FR-DL-07, D-5 | PDF country profile | MAN | For 3 countries (incl. one with a long name): PDF opens in a standard reader; content per PS §6.3; correct in FR and EN; fonts embedded; sex stated; source present | 1.0 (FR/EN), 1.1 (AR) | S |
| AC-DL-10 | FR-DL-08 | Link to NCD-RisC | MAN | Link to the original download page present in Download Center and About the Data; it opens the correct page | 1.0+ | M |
| AC-DL-11 | T-9 | Files open correctly | MAN | Each CSV opens in Excel (Windows) with correct accents (e.g. "Côte d'Ivoire", "São Tomé") and in Python with the same content | 1.0+ | M |
| AC-DL-12 | SC-9 | Context survives outside DIA | MAN | Each download type, opened outside DIA, shows source, definition, period and units | 1.0+ | M |

### 3.8 About the Data (AC-ABT)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-ABT-01 | FR-ABT-01, METH §2.2 | Source and nature of estimates | REV | NCD-RisC, the 2024 study and modelled estimates explained, including the approved plain-language text | 1.0+ | M |
| AC-ABT-02 | FR-ABT-02 | Definitions | REV | Every indicator, crude vs age-standardised and 95% uncertainty intervals defined in plain language | 1.0+ | M |
| AC-ABT-03 | FR-ABT-03, SC-1 | Coverage table | AUTO + MAN | 54 states with sub-region (M49 code and name) and availability; matches the reference table | 1.0+ | M |
| AC-ABT-04 | FR-ABT-04 | Limitations | REV | All limitations of DD §15 / METH §13.2 stated, including countries with few or no surveys, no causality, no sub-national data, period ending 2022 | 1.0+ | M |
| AC-ABT-05 | FR-ABT-05, NFR-13 | Citation, licence, acknowledgements | REV | Full citation; licence status stated truthfully (paper CC BY 4.0; data files: academic, non-commercial use only, with the exact NCD-RisC attribution statement); acknowledgements | 1.0+ | M |
| AC-ABT-06 | FR-ABT-06, NFR-02 | DIA processing steps | REV | Steps P-1…P-11 summarised; manifest information (download date, fingerprints) shown | 1.0+ | M |
| AC-ABT-07 | NC-3 | Rounding note | REV | One sentence explains that displayed differences come from unrounded values | 1.0+ | M |
| AC-ABT-08 | NFR-12, TA §11.5, §15 | Privacy and third parties | REV | States that DIA collects no personal data and that the map loads its base geometry from Plotly's CDN | 1.0+ | M |
| AC-ABT-09 | PV-8, PV-10 | Source facts confirmed by NCD-RisC | REV | States that central values are posterior means and that South Sudan estimates before its formation apply to an equivalent territory; no claim about Sudan before 2011 | 1.0+ | M |

### 3.9 Languages (AC-I18N)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-I18N-01 | FR-I18N-01, LS-1, LS-2 | Language selector | MAN | Visible on every section at all widths; V1.0 lists "English · Français" only | 1.0+ | M |
| AC-I18N-02 | I-8, LS-7 | Arabic hidden in V1.0 | AUTO | Arabic cannot be selected in V1.0, including via `?lang=ar` (falls back to English) | 1.0 | M |
| AC-I18N-03 | LS-3, SP-2 | First-visit language | MAN | Browser in French → French; in English or another language → English | 1.0+ | S |
| AC-I18N-04 | T-1, MT-1, SC-7 | Key parity | AUTO | 0 missing and 0 extra keys in `fr.json` vs `en.json` (V1.0) and in `ar.json` (V1.1) | 1.0+ | M |
| AC-I18N-05 | T-2 | Placeholder parity | AUTO | Every translation has exactly the placeholders of its English source | 1.0+ | M |
| AC-I18N-06 | T-3, FR-I18N-04 | No hard-coded text | AUTO + REV | Code search of `app_pages/`, `dia/ui/`, `dia/charts/` finds no user-visible literal text outside translation calls (allowed: codes, file names) | 1.0+ | M |
| AC-I18N-07 | FR-I18N-02, T-6 | Everything translated | MAN | Every section and sub-view in French: navigation, labels, buttons, filters, messages, explanations, chart titles, axes, legends, tooltips, PNG text; remaining Streamlit built-in English texts listed (RTL-F) | 1.0+ | M |
| AC-I18N-08 | T-4, I18N §6 | Glossary and forbidden terms | AUTO | Forbidden terms: 0 hits; glossary terms used consistently (automated check on key terms) | 1.0+ | M |
| AC-I18N-09 | T-5, FR-I18N-07, I18N §9.2 | Formatting | AUTO | All examples of I18N §9.2 produced exactly in EN and FR (12.4% / 12,4 %, intervals with en dash, true minus, years never grouped) | 1.0+ | M |
| AC-I18N-10 | FR-I18N-05, I-4 | Country names | MAN | Official names where precision matters (About, downloads, PDF), short names in charts, map and lists, in the active language; 10 names checked against the reference table | 1.0+ | M |
| AC-I18N-11 | MT-2, MT-4 | Missing-key fallback | AUTO | A deliberately removed key shows the English text (never the key or a blank) and is logged | 1.0+ | M |
| AC-I18N-12 | T-7 | Text length | MAN | No truncated or overflowing French text in buttons, cards, navigation at 375 px | 1.0+ | M |
| AC-I18N-13 | T-10 | French review | REV | Owner has reviewed the French glossary terms (I-10) and the full French interface | 1.0 | M |
| AC-I18N-14 | T-10, D-6 | Arabic review | REV | Arabic reviewer has reviewed and approved terminology and interface | 1.1 | M |
| AC-I18N-15 | NFR-08 | Parity | MAN | Each released language offers the same sections, features and downloads | 1.0+ | M |

### 3.10 Right-to-left (AC-RTL, V1.1)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-RTL-01 | FR-I18N-03, T-8 | Layout mirrored | MAN | In Arabic, every section at 3 widths: content right-aligned and mirrored; no broken layout (SC-8) | 1.1 | M |
| AC-RTL-02 | BD-1…BD-5 | Mixed text | MAN | Numbers, intervals, acronyms (NCD-RisC, ISO3) display in the right order in 20 sampled Arabic strings | 1.1 | M |
| AC-RTL-03 | RTL-D, RTL-E, U-12 | Charts and maps | MAN | Time axes left-to-right; legends/titles placed for RTL; map not mirrored | 1.1 | M |
| AC-RTL-04 | UX §5 | Arabic typography | MAN | Noto Sans Arabic used for Arabic text, Inter for Latin; Arabic letters correctly joined | 1.1 | M |
| AC-RTL-05 | I-3 | Digits | AUTO | Western digits 0–9 everywhere in Arabic | 1.1 | M |
| AC-RTL-06 | CV-7 (TA) | Flicker | MAN | Any brief left-to-right flash when changing page is recorded; if present, it is documented as a known limitation | 1.1 | S |
| AC-RTL-07 | NFR-08 | Architecture ready in V1.0 | AUTO + MAN | V1.0 already has: direction declared per language in one place; `ar.json` file structure; Arabic name columns in the reference table; SP-3 result recorded | 1.0 | M |

### 3.11 Visual design (AC-UX)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-UX-01 | UX §3, U-1b | Tokens | AUTO + MAN | Theme and chart template use only the approved tokens (no stray hex values outside the token definitions, code search) | 1.0+ | M |
| AC-UX-02 | UX §2.1, NFR-05 | Overload limits | MAN (§4.2) | Per view: ≤ 4 KPI cards, ≤ 1 primary + 2 secondary charts, ≤ 4 always-visible filters, ≤ 5 countries, ≤ 3 introductory sentences, 1 decimal | 1.0+ | M |
| AC-UX-03 | U-2, CA-4 | Women/men encoding | MAN | Women teal-chart ● and men amber-dark ◆, always with labels; no dashed lines | 1.0+ | M |
| AC-UX-04 | U-6 | Baselines | MAN | Bar charts start at zero; dot plots and line charts are not forced to zero | 1.0+ | M |
| AC-UX-05 | UX §1.4 | No alarm colours | MAN | No red or traffic-light colours for health values; error states in amber-tint | 1.0+ | M |
| AC-UX-06 | UX §3.6 | Logo | MAN | Logo adapted to the palette, in the header, links to Overview | 1.0+ | S |
| AC-UX-07 | UX §5, TA §12.2 | Fonts | MAN | Inter loaded from DIA's own files (no request to an external font service, checked in the browser's network tab) | 1.0+ | M |
| AC-UX-08 | TA §11.1 | Screen and export identical | MAN | A chart and its PNG match (same colours, marks, labels), apart from the export additions | 1.0+ | M |

### 3.12 Accessibility (AC-A11Y)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-A11Y-01 | NFR-06, CA-1, CA-2, AC-1 | Text contrast | AUTO + MAN | Every token pair used for text ≥ 4.5:1 (≥ 3:1 for large text), computed automatically; spot check of 5 screens with a contrast checker | 1.0+ | M |
| AC-A11Y-02 | CA-3 | Non-text contrast | AUTO | Chart marks, input borders and focus indicators ≥ 3:1 against adjacent colours. Classes of the map colour scale may be lower when the exact values are also given as text in the list and tooltips (approved 24 Dec 2026) | 1.0+ | M |
| AC-A11Y-03 | CA-4, AC-5 | Not by colour alone | MAN | Every colour-coded meaning also has a label, shape or icon | 1.0+ | M |
| AC-A11Y-04 | AC-2, U-10 | Text alternatives | MAN | Every chart has an accessible description (`alt`) and a data-table view or companion list | 1.0+ | S |
| AC-A11Y-05 | AC-3 | Keyboard | MAN | Navigation, filters, selectors and download buttons usable with the keyboard only, with visible focus | 1.0+ | S |
| AC-A11Y-06 | AC-4, CV-8, SP-3 | Page language | MAN | Page language declared for the active language; if Streamlit prevents it, the gap is documented (waiver rule §1.3) | 1.0+ | S |
| AC-A11Y-07 | AC-6 | No animation | MAN | No auto-moving or animated content | 1.0+ | S |
| AC-A11Y-08 | AC-7 | Zoom 200% | MAN | At 200% browser zoom, no content lost on 3 sample pages | 1.0+ | S |
| AC-A11Y-09 | AC-8 | Meaningful labels | REV | Buttons and links meaningful out of context ("Download Cameroon data", not "Click here") | 1.0+ | S |
| AC-A11Y-10 | NFR-06 | Gaps documented | REV | Accessibility limitations caused by Streamlit are listed in the acceptance record and in About the Data | 1.0+ | M |

### 3.13 Responsiveness (AC-RESP)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-RESP-01 | NFR-07 | Three widths | MAN (§4.4) | Every section and sub-view usable at 1280, 768 and 375 px: no horizontal page scrolling, no overlapping text, charts readable | 1.0+ | M |
| AC-RESP-02 | PS mobile rules | Mobile adaptations | MAN | Mobile-specific behaviours of PS (e.g. 2 headline facts + "More figures", stacked entry points) applied | 1.0+ | M |

### 3.14 Performance (AC-PERF)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-PERF-01 | NFR-09, SP-6 | First load | MAN | Median of 3 measurements on the reference machine (local run, warm server): < 5 s | 1.0+ | S |
| AC-PERF-02 | NFR-09 | View update | MAN | Median of 3 measurements for: change sex, change country, switch sub-view: < 2 s | 1.0+ | S |
| AC-PERF-03 | TA §13 | Exports | MAN | PNG < 3 s after the first export; PDF shows a spinner and completes | 1.0+ | S |

### 3.15 Privacy, security and configuration (AC-SEC)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-SEC-01 | NFR-12 | No personal data | MAN + AUTO | No input field collects personal data; no cookie or storage set by DIA, with one exception approved on 22 Dec 2026: the light/dark choice, a display preference that is not personal data, is stored in the visitor's own browser when they press the button; `browser.gatherUsageStats = false` | 1.0+ | M |
| AC-SEC-02 | ES-1 | No traceback to users | AUTO + MAN | `client.showErrorDetails = "none"`; a forced error shows the friendly translated message | 1.0+ | M |
| AC-SEC-03 | ES-4 | Viewer toolbar | MAN | `client.toolbarMode = "viewer"` | 1.0+ | S |
| AC-SEC-04 | ES-6 | Safe HTML | REV | Injected HTML only from DIA's files; inserted values escaped (code review) | 1.0+ | M |
| AC-SEC-05 | ES-7 | No secrets in Git | MAN | No `secrets.toml`, key or password in the repository history | 1.0+ | M |

### 3.16 Reproducibility, maintainability and documentation (AC-REP)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-REP-01 | NFR-10, SC-10 | Fresh-clone rebuild | MAN | Following only the README, on a fresh clone in a new folder: environment created, pipeline run, app started, processed files identical to the reference build | 1.0+ | M |
| AC-REP-02 | TA-9 | Exact versions | AUTO | Every line of `requirements.txt` pins an exact version | 1.0+ | M |
| AC-REP-03 | NFR-11, TA §5 | Structure | REV | Repository matches TA §5.1; pages contain no data filtering, statistics or formatting logic; notebooks not imported | 1.0+ | M |
| AC-REP-04 | AP-5 | Tests | AUTO | Full automated test suite passes: 0 failures | 1.0+ | M |
| AC-REP-05 | NFR-13 | Attribution in README | REV | README contains the full NCD-RisC citation | 1.0+ | M |
| AC-REP-06 | Doc 1 §9 | Documentation | REV | README explains purpose, data download, installation, pipeline, launch, tests and limitations; the 8 documents are in `docs/` | 1.0+ | M |
| AC-REP-07 | NFR-14 | Proportionality | REV | No database, authentication, backend server or extra web framework | 1.0+ | M |
| AC-REP-08 | TA §19 | Spikes recorded | REV | Outcome of SP-1…SP-6 (pass, or fallback used) recorded in the acceptance record | 1.0 | M |
| AC-REP-09 | SC-12 | Owner can explain key decisions | REV (self-assessment) | Owner explains in her own words: crude vs age-standardised, intervals and overlap, sub-region method, coverage gaps | 1.0 | S |

### 3.17 Usability (AC-USE)

| ID | Covers | Criterion | Method | Pass threshold | Rel. | Pri. |
|---|---|---|---|---|---|---|
| AC-USE-01 | NFR-04, SC-5 | Find a country's latest estimate | USER (§5) | At least 3 participants who have never used DIA each find the latest estimate for a named country in under 30 s, without instructions | 1.0 | S |

---

## 4. Manual checklists

### 4.1 Chart and view checklist (every chart, every view) — SC-3, SC-4, METH §14.2

For each chart: ☐ title ☐ indicator ☐ estimate type ☐ sex ☐ age range ☐ year/period ☐ unit (%) ☐ source ☐ 95% interval visible or one interaction away ☐ "How to read" expander ☐ summary labelled "median of country estimates" where relevant ☐ women and men separate ☐ crude and age-standardised not mixed ☐ descriptive wording only.

**Pass:** every box ticked for 100% of charts.

### 4.2 View overload checklist — UX §2.1

For each view: count KPI cards, charts, always-visible filters, countries, introductory sentences; check decimals. **Pass:** all within limits.

### 4.3 Downloads checklist

For each download type and each released language: ☐ opens outside DIA ☐ correct language per I-6 ☐ sex stated ☐ source and citation ☐ definitions and units ☐ period ☐ DIA version and data date ☐ missing values documented ☐ accents/Arabic display correctly.

### 4.4 Section × width × language checklist — T-6

A grid of 5 sections (plus sub-views) × 3 widths × released languages. Each cell: ☐ no overflow ☐ no truncation ☐ alignment correct ☐ navigation reachable ☐ language selector visible.

### 4.5 Wording review

Full read of every translation file, Markdown content file, README and metadata template against METHODOLOGY §14.1 and I18N §6.4.

### 4.6 Value spot-check sample (AC-SCI-08)

Twelve displayed values, compared with the raw file after NC-1 rounding, covering: a large country, a small island state, South Sudan, a North African country, women and men, a crude estimate, an age-standardised estimate, 1990 and 2022, a treatment value (30+), an age-specific value, and one interval bound. The exact list is chosen by the owner at test time and recorded.

---

## 5. User test protocol (AC-USE-01) [APPROVED 21 Dec 2026 — decision AC-D4]

| Item | Protocol |
|---|---|
| Participants | At least 3 people who have never seen DIA (friends, family or classmates are fine); no expertise required |
| Consent | Verbal agreement; no names recorded, only "Participant 1, 2, 3" |
| Task | "Find the most recent estimated diabetes prevalence for women in [country]." Country chosen by the tester, not shown on the Overview |
| Conditions | DIA open on the Overview; no explanation given; language of the participant's choice (FR or EN) |
| Measure | Time from the start signal to the moment the participant reads the value aloud; success = correct value |
| Pass | At least 3 participants succeed in under 30 s |
| If someone fails | Note where they hesitated; fix if it reveals a design problem; it does not block V1.0 (Should) but is recorded |

No personal or health data are collected; the test concerns DIA's interface only.

---

## 6. Defects

| Severity | Definition | Effect on release |
|---|---|---|
| **Blocker** | A 🔒 integrity criterion fails, or DIA cannot start | Release impossible until fixed |
| **Major** | A Must criterion fails | Release impossible until fixed or waived (§1.3) |
| **Minor** | A Should/Could criterion fails, or a cosmetic issue | Release possible; listed in the release notes |

Each defect is recorded with: ID, criterion, description, steps to reproduce, severity, status, fix reference.

---

## 7. Acceptance record

For each release, a Markdown file `docs/acceptance/acceptance_record_v1.0.md` (and later `v1.1`) [APPROVED 21 Dec 2026 — decision AC-D5] contains:

1. Environment (machine, OS, browsers, Python and package versions, data fingerprints from the manifest).
2. One line per criterion: ID, verdict, date, evidence reference.
3. Spike outcomes (AC-REP-08).
4. Waivers and deferrals with the owner's approval.
5. Open defects.
6. Known limitations (Streamlit, accessibility gaps, licence status).
7. Signature: "Accepted by the project owner on [date]" (V1.0); plus the Arabic reviewer's approval (V1.1).

Screenshots used as evidence go in `docs/acceptance/evidence/`.

---

## 8. Success criteria coverage (Doc 1 §12)

| SC | Covered by |
|---|---|
| SC-1 | AC-DATA-04, AC-ABT-03 |
| SC-2 | AC-DATA-10, AC-SCI-08 |
| SC-3 | AC-SCI-03, checklist §4.1 |
| SC-4 | AC-SCI-04, checklist §4.1 |
| SC-5 | AC-USE-01 |
| SC-6 | §9 (this table of all Must requirements) |
| SC-7 | AC-I18N-04 |
| SC-8 | AC-RTL-01 |
| SC-9 | AC-DL-12 |
| SC-10 | AC-REP-01 |
| SC-11 | AC-SCI-05 |
| SC-12 | AC-REP-09 |

---

## 9. Requirements traceability (Doc 1 → criteria)

| Requirement | Criteria |
|---|---|
| FR-GEN-01 | AC-GEN-01 |
| FR-GEN-02 | AC-GEN-02 |
| FR-GEN-03 | AC-GEN-03 |
| FR-GEN-04 | AC-GEN-04 |
| FR-GEN-05 | AC-SCI-03 |
| FR-GEN-06 | AC-SCI-04 |
| FR-GEN-07 | AC-DATA-09, AC-SCI-18 |
| FR-GEN-08 | AC-GEN-06 |
| FR-GEN-09 | AC-GEN-08 |
| FR-GEN-10 | AC-SCI-01 |
| FR-GEN-11 | AC-SCI-02 |
| FR-IND-01 | AC-SCI-14, AC-EXP-08 |
| FR-IND-02 | AC-EXP-08, AC-SCI-15 (treatment indicator present in profile, map and downloads) |
| FR-IND-03 | AC-SCI-14 |
| FR-IND-04 | AC-SCI-15 |
| FR-IND-05 | AC-TRD-03 |
| FR-IND-06 | AC-SCI-16 |
| FR-OVR-01…04 | AC-OVR-01…05 |
| FR-EXP-01 | AC-EXP-01…05 |
| FR-EXP-02 | AC-EXP-06 |
| FR-EXP-03 | AC-EXP-08 |
| FR-EXP-04 | AC-EXP-09 |
| FR-EXP-05 | AC-EXP-10, AC-EXP-11 |
| FR-EXP-06 | AC-SCI-12, AC-SCI-13, AC-EXP-12 |
| FR-EXP-07 | AC-SCI-20 |
| FR-EXP-08 | AC-GEN-07 |
| FR-TRD-01 | AC-TRD-01 |
| FR-TRD-02 | AC-TRD-02 |
| FR-TRD-03 | AC-TRD-03 |
| FR-TRD-04 | AC-TRD-04 |
| FR-TRD-05 | AC-TRD-05 |
| FR-DL-01 | AC-DL-01 |
| FR-DL-02 | AC-DL-02 |
| FR-DL-03 | AC-DL-05 |
| FR-DL-04 | AC-DL-06, AC-DL-07 |
| FR-DL-05 | AC-DL-05, AC-DL-03 |
| FR-DL-06 | AC-DL-04, AC-DL-08 |
| FR-DL-07 | AC-DL-09 |
| FR-DL-08 | AC-DL-10 |
| FR-ABT-01…06 | AC-ABT-01…06 |
| FR-I18N-01 | AC-I18N-01 |
| FR-I18N-02 | AC-I18N-07 |
| FR-I18N-03 | AC-RTL-01…05 (V1.1), AC-RTL-07 (V1.0) |
| FR-I18N-04 | AC-I18N-06 |
| FR-I18N-05 | AC-I18N-10 |
| FR-I18N-06 | AC-GEN-04 |
| FR-I18N-07 | AC-I18N-09 |
| FR-DATA-01 | AC-DATA-01 |
| FR-DATA-02 | AC-DATA-12 |
| FR-DATA-03 | AC-DATA-04 |
| FR-DATA-04 | AC-DATA-14 |
| FR-DATA-05 | AC-DATA-10 |
| FR-DATA-06 | AC-DATA-16 |
| FR-DATA-07 | AC-DATA-17 |
| NFR-01 | AC-SCI-05…07, AC-SCI-21 |
| NFR-02 | AC-DATA-13, AC-ABT-06 |
| NFR-03 | AC-SCI-04 |
| NFR-04 | AC-USE-01 |
| NFR-05 | AC-UX-02 |
| NFR-06 | AC-A11Y-01…10 |
| NFR-07 | AC-RESP-01, AC-RESP-02 |
| NFR-08 | AC-I18N-15, AC-RTL-07 |
| NFR-09 | AC-PERF-01…03 |
| NFR-10 | AC-REP-01, AC-REP-02, AC-DATA-12 |
| NFR-11 | AC-REP-03 |
| NFR-12 | AC-SEC-01, AC-ABT-08 |
| NFR-13 | AC-DL-05, AC-GEN-06, AC-REP-05 |
| NFR-14 | AC-REP-07 |

Every Must requirement of Doc 1 has at least one criterion.

---

## 10. Items that depend on pending verifications

| Pending item | Criteria affected | Until resolved |
|---|---|---|
| PV-6 licence (NCD-RisC answer) | AC-DATA-16, AC-DATA-17, AC-DL-01, AC-DL-02, AC-ABT-05 | **Resolved 22 Dec 2026** (non-commercial only): gate open in V1.0 |
| PV-7 countries with no survey data | AC-SCI-19, AC-EXP-07 | Flag hidden |
| PV-8 Sudan borders before 2011 (South Sudan resolved 22 Dec 2026) | AC-ABT-09 | No claim about Sudan |
| PV-10 mean vs median | AC-ABT-09 | **Resolved 22 Dec 2026:** posterior mean |
| SP-1…SP-6 | AC-GEN-02, AC-EXP-05/06, AC-DL-06, AC-A11Y-06, AC-PERF | Fallbacks of TA §19 |
| Arabic reviewer (D-6) | AC-I18N-14, all AC-RTL | V1.1 not released |

---

## 11. Divergences and additions to earlier documents

| # | Topic | Earlier documents | This document |
|---|---|---|---|
| DV-8-1 | Rounding and comparison rules | Not specified precisely (1 decimal only, UX §2.1) | NC-1…NC-7 define them (decision AC-D2). **Applied 21 Dec 2026:** METHODOLOGY.md v1.1 (§7.1b, §7.5 rule 0) and I18N_GUIDELINES.md v1.2 (§9.2) now reference §2.3 |
| DV-8-2 | Touching intervals | METHODOLOGY §7.5 does not say | Touching = overlapping (NC-4), the conservative choice |
| DV-8-3 | User test protocol | NFR-04 "at least 3 people" | Protocol in §5 |

---

## 12. Decisions (all approved 21 Dec 2026)

| ID | Decision | Status and choice |
|---|---|---|
| AC-D1 | Release rule for V1.0 | **[APPROVED 21 Dec 2026]** All Must pass (or waived for documented tool limits), all 🔒 integrity criteria pass with no waiver possible, Should items pass or are deferred and listed |
| AC-D2 | Numerical conventions | **[APPROVED 21 Dec 2026]** NC-1…NC-7: rounding half away from zero to 1 decimal; differences from unrounded values; touching intervals count as overlapping; strict "higher"; standard median |
| AC-D3 | Test environment | **[APPROVED 21 Dec 2026]** Your Windows computer; Chrome + Edge (+ Firefox if available); 3 widths by browser emulation, plus a real phone if available |
| AC-D4 | User test | **[APPROVED 21 Dec 2026]** 3 people new to DIA, one timed task, pass if 3 succeed in < 30 s; Should (does not block V1.0) |
| AC-D5 | Acceptance record | **[APPROVED 21 Dec 2026]** A Markdown record in `docs/acceptance/`, signed by you (and by the Arabic reviewer for V1.1) |
| AC-D6 | Independent recomputation (INDEP) | **[APPROVED 21 Dec 2026]** You recompute headline facts, sub-region medians and a few changes from the raw file in a spreadsheet or separate notebook, as the strongest proof of correctness (and good practice for your learning) |

---

## 13. References

PROJECT_REQUIREMENTS.md v1.0 (§7, §8, §12); DATA_DICTIONARY.md v1.1 (§1.3, §6, §14, §15); METHODOLOGY.md v1.0 (§4.2, §7, §8, §9, §10, §14); UX_UI_GUIDELINES.md v1.1 (§2, §3, §4, §13, §14, §15, §20); PAGE_SPECIFICATIONS.md v1.1; I18N_GUIDELINES.md v1.1 (§6.4, §9, §14, §15); TECHNICAL_ARCHITECTURE.md v1.0 (§5, §6, §11, §13, §15, §19). WCAG 2.2 (W3C Recommendation) for accessibility criteria.

---

*End of ACCEPTANCE_CRITERIA.md v1.3 — v1.0 validated 21 Dec 2026; v1.1 answers from NCD-RisC and v1.2 light/dark preference, 22 Dec 2026; v1.3 map colours, 24 Dec 2026.*

# DATA_DICTIONARY.md — Diabetes Insights Africa (DIA)

| Field | Value |
|---|---|
| Document | 2 of 8 — Data Dictionary |
| Version | 1.2 |
| Date | 2026-12-18 |
| Owner | Stay (project owner) |
| Status | **Validated by the project owner on 18 Dec 2026; v1.1 (21 Dec 2026): short country names added to the reference table (approved I-4); v1.2 (22 Dec 2026): answers received from NCD-RisC (PV-6, PV-8, PV-10)** |
| Depends on | PROJECT_REQUIREMENTS.md v1.0 (validated 18 Dec 2026) |
| Evidence base | (1) Local read-only inspection of the three raw files, 18 Dec 2026 (report `data_inspection_ncd_risc.md`); (2) NCD-RisC, *Lancet* 2024 (main text); (3) UN M49 standard |

---

## 0. How to read this document

This document describes **the data DIA uses, exactly as they are**, and the reference tables DIA adds to them. It does not decide how the data are analysed (METHODOLOGY.md) or how the pipeline is coded (TECHNICAL_ARCHITECTURE.md).

Status labels are the same as in PROJECT_REQUIREMENTS.md:

| Label | Meaning in this document |
|---|---|
| **[VERIFIED — FILE]** | Checked directly in the raw files during the 18 Dec 2026 inspection. |
| **[VERIFIED — SOURCE]** | Stated in the NCD-RisC 2024 paper or official documentation. |
| **[APPROVED]** | Project decision validated by the owner. |
| **[RECOMMENDATION]** | Proposed here; not binding until approved. |
| **[PENDING VERIFICATION]** | Not yet confirmed; must not be presented as fact. |

Column names of the raw files are written in `code font`, exactly as they appear, including spaces and capital letters.

---

## 1. Data source

### 1.1 NCD Risk Factor Collaboration (NCD-RisC)

| Item | Value | Status |
|---|---|---|
| Producer | NCD Risk Factor Collaboration (NCD-RisC), a worldwide network of health scientists | [VERIFIED — SOURCE] |
| Study | *Worldwide trends in diabetes prevalence and treatment from 1990 to 2022: a pooled analysis of 1108 population-representative studies with 141 million participants* | [VERIFIED — SOURCE] |
| Publication | *The Lancet*, 2024;404(10467):2077–2093. DOI 10.1016/S0140-6736(24)02317-1. Correction: *Lancet* 2025;405(10485):1146 | [VERIFIED — SOURCE] |
| Input data | 1,108 population-based studies, 141 million participants aged 18+, conducted 1980–2022; 833 studies contributed treatment data | [VERIFIED — SOURCE] |
| Countries modelled | 200 countries and territories; at least one study for 175 of them; **25 countries had no data for women and 26 for men** | [VERIFIED — SOURCE] (paper and appendix) |
| Model | Bayesian hierarchical model. Countries with few or no data borrow more information from other countries through a geographical hierarchy, which widens their uncertainty | [VERIFIED — SOURCE] |
| Download page | https://ncdrisc.org/data-downloads-diabetes.html | [VERIFIED — SOURCE] |
| Code and input-data deposit | Zenodo record 13987398 (CC BY 4.0 and BSD-3-Clause), https://zenodo.org/records/13987398 | [VERIFIED — SOURCE] |

### 1.2 Licence and reuse

| Question | Current answer | Status |
|---|---|---|
| Licence of the paper | CC BY 4.0 | [VERIFIED — SOURCE] |
| Licence of the Zenodo deposit (model code and input data) | CC BY 4.0 / BSD-3-Clause | [VERIFIED — SOURCE] |
| Terms of the downloadable estimate files used by DIA | **Academic, non-commercial use only**, with the attribution statement below | [CONFIRMED BY NCD-RisC, 22 Dec 2026] — PV-6 |
| Right to use the data in DIA | Yes, under these terms | [CONFIRMED BY NCD-RisC, 22 Dec 2026] |
| Right to redistribute transformed data (GitHub, Download Center) | Yes, under the same terms: the request sent to NCD-RisC described the public GitHub repository and the CSV downloads, and permission was given for the use described | [CONFIRMED BY NCD-RisC, 22 Dec 2026] — governs FR-DATA-06/07 |

**Required attribution statement** (word for word, wherever the data are shown or shared):

> The estimates presented here are sourced from the NCD Risk Factor Collaboration (NCD-RisC) and are publicly available at ncdrisc.org. The data should be interpreted in accordance with the methods and limitations described in the relevant NCD-RisC publication(s).

Rules: the English statement is never shortened, reworded or replaced by a translation (a translation may be shown next to it); the non-commercial limit is stated next to the data; no licence allowing commercial use may be applied to the data. The data terms are separate from any licence given to DIA's code. Public notice: `data/README.md`.

### 1.3 Provenance record

To make DIA reproducible, the exact files used must be identifiable even if NCD-RisC later publishes a new version.

| Item | Value | Status |
|---|---|---|
| Release | NCD-RisC diabetes estimates, 2024 release (dm-2024) | [VERIFIED — SOURCE] |
| Download URLs | `https://ncdrisc.org/downloads/dm-2024/<filename>` (see §2) | From project brief |
| Download date | 18 December 2026 | Provided by the owner |
| File fingerprints (SHA-256) | See table below (computed 18 Dec 2026; evidence file `raw_data_checksums_2026-12-18.md`) | [APPROVED] and recorded |

| File | Size (bytes) | SHA-256 |
|---|---|---|
| `NCD_RisC_Lancet_2024_Diabetes_age_standardised_countries.csv` | 2,099,720 | `08b48df3cc1fe2c74847cc329790909bbfbdeb0756e228ca3df6147950dc8e25` |
| `NCD_RisC_Lancet_2024_Diabetes_crude_countries.csv` | 1,956,088 | `7fcfe4bd3d1d64566d318707738aafbcc9aa0f40d2b1ddc62270b12fbc2bc0dd` |
| `NCD_RisC_Lancet_2024_Diabetes_age_specific_countries.zip` (the ZIP as a whole) | 8,827,664 | `f4a85eb82e7be2d8e3720187cd0a082677f2d3e5b2385b91f8577f83ad5b1d97` |

> **Why a fingerprint?** A SHA-256 hash is a short code computed from a file's content. If one byte changes, the code changes. Recording it proves later that DIA was built from these exact files.

---

## 2. Original dataset files

All three files are stored in `data/raw/`, are git-ignored ([APPROVED]) and must never be modified (FR-DATA-01).

| Short name | Filename | Size | Shape (rows × columns) | Content | Status |
|---|---|---|---|---|---|
| **STD** | `NCD_RisC_Lancet_2024_Diabetes_age_standardised_countries.csv` | 2.1 MB | 13,200 × 11 | Age-standardised estimates, one row per country × sex × year | [VERIFIED — FILE] |
| **CRUDE** | `NCD_RisC_Lancet_2024_Diabetes_crude_countries.csv` | 1.96 MB | 13,200 × 11 | Crude estimates, one row per country × sex × year | [VERIFIED — FILE] |
| **AGE** | `NCD_RisC_Lancet_2024_Diabetes_age_specific_countries.zip` → contains `NCD_RisC_Lancet_2024_Diabetes_age_specific_countries.csv` (27.6 MB) | 8.8 MB (zip) | 198,000 × 11 | Age-specific estimates, one row per country × sex × year × age group | [VERIFIED — FILE] |

**File format (all three)** [VERIFIED — FILE]: UTF-8 without byte-order mark, ASCII characters only, comma separator, double-quote as quote character, Windows (CRLF) line endings, one header row.

**Row arithmetic** [VERIFIED — FILE]:
- STD and CRUDE: 200 countries × 2 sexes × 33 years = **13,200**.
- AGE: 200 × 2 × 33 × 15 age groups = **198,000**.

> **[APPROVED] 18 Dec 2026** STD and CRUDE are ordinary CSV files and are read normally. Only the AGE file is zipped: it is read directly from the ZIP in memory and is not extracted into `data/raw/`. This keeps the raw folder identical to what was downloaded and avoids a manual unzip step on every new machine (reproducibility).

---

## 3. Variable definitions

### 3.1 Columns of STD and CRUDE

The two files have **identical column names** [VERIFIED — FILE].

| # | Column (exact name) | Meaning | Type | Values / range | Status |
|---|---|---|---|---|---|
| 1 | `Country/Region/World` | Country or territory name, in NCD-RisC's spelling. Despite the header, **contains only countries/territories** (no region or world rows) | text | 200 unique names | [VERIFIED — FILE] |
| 2 | `ISO` | ISO 3166-1 alpha-3 country code. One code ↔ one name | text (3 capital letters) | 200 unique codes | [VERIFIED — FILE] |
| 3 | `Sex` | Population group | text | `Men`, `Women` (6,600 rows each). **No combined value** | [VERIFIED — FILE] |
| 4 | `Year` | Calendar year of the estimate | integer | 1990–2022 (33 years, no gaps) | [VERIFIED — FILE] |
| 5 | `Age` | Type of estimate (not an age) | text | STD: `Age-standardised` only. CRUDE: `Crude` only | [VERIFIED — FILE] |
| 6 | `Prevalence of diabetes (18+ years)` | Estimated proportion of adults aged 18+ with diabetes (definition in §9) | decimal | STD 0.0179–0.3691; CRUDE 0.0238–0.3630 | [VERIFIED — FILE] |
| 7 | `Prevalence of diabetes (18+ years) lower 95% uncertainty interval` | Lower bound of the 95% credible interval of column 6 | decimal | STD 0.0086–0.2963; CRUDE 0.0074–0.2891 | [VERIFIED — FILE] |
| 8 | `Prevalence of diabetes (18+ years) upper 95% uncertainty interval` | Upper bound of the 95% credible interval of column 6 | decimal | STD 0.0253–0.5401; CRUDE 0.0375–0.5501 | [VERIFIED — FILE] |
| 9 | `Proportion of people with diabetes who were treated (30+ years)` | Estimated proportion of **people with diabetes** aged 30+ who use diabetes medication (definition in §9) | decimal | STD 0.0557–0.8604; CRUDE 0.0430–0.8796 | [VERIFIED — FILE] |
| 10 | `Proportion of people with diabetes who were treated (30+ years) lower 95% uncertainty interval` | Lower bound for column 9 | decimal | STD 0.0154–0.7415; CRUDE 0.0137–0.7638 | [VERIFIED — FILE] |
| 11 | `Proportion of people with diabetes who were treated (30+ years) upper 95% uncertainty interval` | Upper bound for column 9 | decimal | STD 0.1163–0.9456; CRUDE 0.0902–0.9566 | [VERIFIED — FILE] |

*Ranges above are worldwide (200 countries). African ranges will be computed during preparation.*

### 3.2 Columns of AGE

Columns 1–4 are identical to STD/CRUDE. Columns 5–11 differ [VERIFIED — FILE]:

| # | Column (exact name) | Meaning | Type | Values / range | Status |
|---|---|---|---|---|---|
| 5 | `Age` | **Age group** of the estimate (meaning differs from STD/CRUDE) | text | 15 groups (§8.2) | [VERIFIED — FILE] |
| 6 | `Prevalence of diabetes` | Estimated proportion of people in this age group with diabetes. **No "(18+ years)" suffix**, because the age is given by column 5 | decimal | 0.0012–0.7834; never missing | [VERIFIED — FILE] |
| 7 | `Prevalence of diabetes lower 95% uncertainty interval` | Lower bound | decimal | 0.0001–0.6045 | [VERIFIED — FILE] |
| 8 | `Prevalence of diabetes upper 95% uncertainty interval` | Upper bound | decimal | 0.0044–0.9485 | [VERIFIED — FILE] |
| 9 | `Proportion of people with diabetes who were treated` | Estimated proportion of people with diabetes in this age group who were treated | decimal | 0.0089–0.9190; `"NA"` for ages 18–29 | [VERIFIED — FILE] |
| 10 | `Proportion of people with diabetes who were treated lower 95% uncertainty interval` | Lower bound | decimal | 0.0000024–0.7863; `"NA"` for ages 18–29 | [VERIFIED — FILE] |
| 11 | `Proportion of people with diabetes who were treated upper 95% uncertainty interval` | Upper bound | decimal | 0.0337–0.9955; `"NA"` for ages 18–29 | [VERIFIED — FILE] |

---

## 4. Data types

| Column group | Type in raw text | Type when read by pandas (default) | Intended type after preparation [RECOMMENDATION] |
|---|---|---|---|
| Country name | text | `str` | text (kept for traceability only; not displayed, see §6.3) |
| `ISO` | text | `str` | text, 3 capital letters |
| `Sex` | text | `str` | category with two values: `women`, `men` |
| `Year` | integer | `int64` | integer |
| `Age` | text | `str` | split into two fields: estimate type and age group (§14) |
| Indicator and bound columns | decimal text; `"NA"` in AGE treatment columns | `float64` (`"NA"` read as missing) | decimal (float), missing kept as missing |

[VERIFIED — FILE] for the second and third columns.

---

## 5. Units and measurement scales

| Item | Rule | Status |
|---|---|---|
| Storage scale | All indicator values are **proportions between 0 and 1**, not percentages | [VERIFIED — FILE] |
| Display scale | Percentages (value × 100), with the % sign | [APPROVED] 18 Dec 2026 |
| Where to convert | Only at display or export time; processed files keep proportions. This avoids converting twice or rounding stored values | [APPROVED] 18 Dec 2026 |
| Display precision | One decimal for percentages (e.g. 8.4%); never more precision than the uncertainty justifies | [RECOMMENDATION] — to confirm in UX_UI_GUIDELINES.md |
| Differences between values | Expressed in **percentage points** (e.g. "+2.1 percentage points"), never as "%" | [APPROVED] 18 Dec 2026 — detailed in METHODOLOGY.md |
| Raw precision | Values carry many decimals in the files; this precision is a model output, not a measurement precision | [VERIFIED — FILE] (precision); interpretation per source |

> **Why percentage points?** If prevalence rises from 5% to 7%, it has risen by **2 percentage points**, but by **40%** in relative terms. Writing "+2%" would be ambiguous.

---

## 6. Country identifiers and geographical information

### 6.1 Identifier

**`ISO` (ISO 3166-1 alpha-3) is the only join key** for countries [VERIFIED — FILE: unique, one name per code, all valid 3-letter codes]. Country names must never be used to join tables, because NCD-RisC spellings differ from common spellings (§6.3).

### 6.2 Coverage of the DIA scope

| Item | Result | Status |
|---|---|---|
| Entities in each file | 200 countries and territories, no regional or world rows | [VERIFIED — FILE] |
| DIA scope | 54 UN African states | [APPROVED] |
| **Scope present in files** | **54 of 54, in all three files, with identical names across files** | [VERIFIED — FILE] |
| Other African entities in the files | None. ESH (Western Sahara), REU (Réunion), MYT (Mayotte), SHN (Saint Helena), IOT, ATF are absent | [VERIFIED — FILE] |
| African countries with no input survey data (estimates fully borrowed from other countries) | **Provisional list (visual reading of Appendix Figure 1, 18 Dec 2026):** Burundi, Chad, Côte d'Ivoire, Equatorial Guinea, Gabon, Guinea-Bissau, Madagascar, Sierra Leone, South Sudan. **Uncertain at screenshot resolution:** Djibouti. All other African states show at least one data source | [PENDING VERIFICATION] — PV-7: confirm each country against Appendix Table 1 |

> **Important distinction.** "Present in the file" means NCD-RisC published an estimate. It does **not** mean the country had its own survey data. For some countries the estimate relies largely on neighbouring or regional information. PV-7 must be resolved so that About the Data and country profiles can say so.

### 6.3 Reference table: 54 states, M49 sub-regions and source names

Sub-regions follow **UN M49, unmodified** ([APPROVED] D-2). M49 codes: Northern Africa `015`, Western Africa `011`, Middle Africa `017`, Eastern Africa `014`, Southern Africa `018`.

| M49 sub-region | ISO3 — name as written in the NCD-RisC files |
|---|---|
| Northern Africa (015) — 6 | DZA Algeria · EGY Egypt · LBY Libya · MAR Morocco · SDN Sudan · TUN Tunisia |
| Western Africa (011) — 16 | BEN Benin · BFA Burkina Faso · CPV Cabo Verde · CIV Cote d'Ivoire · GMB Gambia · GHA Ghana · GIN Guinea · GNB Guinea Bissau · LBR Liberia · MLI Mali · MRT Mauritania · NER Niger · NGA Nigeria · SEN Senegal · SLE Sierra Leone · TGO Togo |
| Middle Africa (017) — 9 | AGO Angola · CMR Cameroon · CAF Central African Republic · TCD Chad · COG Congo · COD DR Congo · GNQ Equatorial Guinea · GAB Gabon · STP Sao Tome and Principe |
| Eastern Africa (014) — 18 | BDI Burundi · COM Comoros · DJI Djibouti · ERI Eritrea · ETH Ethiopia · KEN Kenya · MDG Madagascar · MWI Malawi · MUS Mauritius · MOZ Mozambique · RWA Rwanda · SYC Seychelles · SOM Somalia · SSD South Sudan · UGA Uganda · TZA Tanzania · ZMB Zambia · ZWE Zimbabwe |
| Southern Africa (018) — 5 | BWA Botswana · SWZ Eswatini · LSO Lesotho · NAM Namibia · ZAF South Africa |

Source names that differ from common or official spellings [VERIFIED — FILE]: `Cote d'Ivoire` (no accent), `Guinea Bissau` (no hyphen), `DR Congo`, `Sao Tome and Principe` (no accent), `Tanzania`.

> **[APPROVED] 18 Dec 2026** Create a separate reference file (e.g. `countries_africa.csv`) maintained by DIA, with: `iso3`, `m49_subregion_code`, `m49_subregion_key`, `name_source` (as in NCD-RisC), `name_en`, `name_fr`, `name_ar` (official UN names), and `name_short_en`, `name_short_fr`, `name_short_ar` (short display names for charts, maps and lists; identical to the official name for most countries) — short names added in v1.1 (I18N_GUIDELINES.md I-4, approved 21 Dec 2026). Display names come from the official UN names in each language (FR-I18N-05), not from the NCD-RisC spelling. The exact source and wording of translations are defined in I18N_GUIDELINES.md. Sub-region display labels (e.g. "Central Africa (UN M49: Middle Africa)") are decided in Document 6.

### 6.4 Borders over time

South Sudan (SSD) has estimates for every year from 1990, although it became independent in 2011; likewise Sudan (SDN) has estimates for the same years. Whether these refer to present-day borders throughout is not stated in the main text of the paper.

| Item | Status |
|---|---|
| South Sudan (SSD): estimates for the years before its formation apply to an equivalent territory | [CONFIRMED BY NCD-RisC, 22 Dec 2026] — PV-8 |
| Sudan (SDN) before 2011 | [PENDING VERIFICATION] — not covered by the answer; DIA makes no claim |

### 6.5 Map geometry

The files contain **no geographical coordinates or boundaries**. Maps need an external boundary source matched on ISO3. Its choice, licence and the disputed-territory display (e.g. Western Sahara, which is not in the data) belong to TECHNICAL_ARCHITECTURE.md and UX_UI_GUIDELINES.md. Requirement FR-EXP-08 (boundary disclaimer) applies.

---

## 7. Time coverage

| Item | Value | Status |
|---|---|---|
| Years | 1990 to 2022 inclusive, annual, 33 years | [VERIFIED — FILE] |
| Gaps | None: every country × sex has all 33 years in every file | [VERIFIED — FILE] |
| Input survey period | 1980–2022 | [VERIFIED — SOURCE] |
| Latest year | 2022 — DIA must not present 2022 as "current" or "today" | [RECOMMENDATION] |
| Nature of annual values | Model estimates for each year, not annual measurements. A country may have had one survey (or none) over the whole period; the yearly series is produced by the model. Time trends combine a linear country trend with a **smooth non-linear component** (second-order Gaussian random walk), organised hierarchically (country, region, super-region, world) | [VERIFIED — SOURCE] (paper and appendix, statistical methods) |

> **Consequence.** Small year-to-year movements must not be interpreted as real annual changes. METHODOLOGY.md will define how trends are described.

---

## 8. Demographic breakdowns

### 8.1 Sex

| Item | Value | Status |
|---|---|---|
| Categories | `Men`, `Women` | [VERIFIED — FILE] |
| Combined (both sexes) estimate | **Not provided in any file** | [VERIFIED — FILE] — confirms assumption A-1 of Document 1 |
| Consequence | Rule FR-GEN-10 applies without exception: no combined value is displayed, invented or computed | [APPROVED] |
| Terminology | NCD-RisC uses "women" and "men" (adults). DIA uses the same terms rather than "female/male" | [APPROVED] 18 Dec 2026 |

### 8.2 Age

| File | Age dimension | Status |
|---|---|---|
| STD | None (all ages combined, age-standardised): prevalence 18+, treatment 30+ | [VERIFIED — FILE] |
| CRUDE | None (all ages combined, crude): prevalence 18+, treatment 30+ | [VERIFIED — FILE] |
| AGE | 15 groups, all present for every country × sex × year | [VERIFIED — FILE] |

**The 15 age groups, in their correct order** [VERIFIED — FILE]:

| Order | Label in file | Prevalence available | Treatment available |
|---|---|---|---|
| 1 | `18-19` | Yes | No (`"NA"`) |
| 2 | `20-24` | Yes | No (`"NA"`) |
| 3 | `25-29` | Yes | No (`"NA"`) |
| 4 | `30-34` | Yes | Yes |
| 5 | `35-39` | Yes | Yes |
| 6 | `40-44` | Yes | Yes |
| 7 | `45-49` | Yes | Yes |
| 8 | `50-54` | Yes | Yes |
| 9 | `55-59` | Yes | Yes |
| 10 | `60-64` | Yes | Yes |
| 11 | `65-69` | Yes | Yes |
| 12 | `70-74` | Yes | Yes |
| 13 | `75-79` | Yes | Yes |
| 14 | `80-84` | Yes | Yes |
| 15 | `85plus` | Yes | Yes |

Notes:
- The first group spans 2 years (18–19); the others span 5 years; the last is open-ended. Charts must not suggest equal-width groups where this matters.
- Labels do not sort correctly as text (alphabetical sorting would misplace groups); **the order above must be set explicitly**.
- `85plus` should be displayed as "85+" (display label, not a data change).

---

## 9. Indicator definitions

### 9.1 Prevalence of diabetes

| Item | Definition | Status |
|---|---|---|
| Diabetes (case definition) | Fasting plasma glucose ≥ 7.0 mmol/L, **or** HbA1c ≥ 6.5%, **or** taking medication for diabetes | [VERIFIED — SOURCE] |
| Prevalence | Proportion of the population group who have diabetes under this definition | [VERIFIED — SOURCE] |
| Population | Adults aged **18+** (STD, CRUDE), or the given age group (AGE) | [VERIFIED — FILE + SOURCE] |
| Type of diabetes | Type 1 and type 2 are **not distinguished**: the biomarker definition covers both | Follows from the definition [VERIFIED — SOURCE] |
| Includes undiagnosed diabetes | Yes: people with high glucose/HbA1c are counted even if never diagnosed | Follows from the definition |

### 9.2 Proportion of people with diabetes who were treated

| Item | Definition | Status |
|---|---|---|
| Definition | "Current use of oral hypoglycaemic drugs or insulin in people with diabetes" | [VERIFIED — SOURCE] (quoted) |
| **Denominator** | **People with diabetes**, aged **30+** (or the given age group ≥ 30) — **not** the whole population | [VERIFIED — SOURCE] |
| Why 30+ | Few people aged 18–29 have diabetes, so treatment estimates for these ages would be unstable | [VERIFIED — SOURCE] |
| What it does not measure | Whether treatment controls blood glucose; diagnosis rates; quality of care; access to care beyond medication use | Follows from the definition |

> **Common misreading to prevent.** "Treated: 30%" means **30% of people with diabetes** aged 30+ were on medication, **not** 30% of all adults. Every label and download must say this.

### 9.3 Uncertainty intervals

| Item | Definition | Status |
|---|---|---|
| Name in files | "lower/upper 95% uncertainty interval" | [VERIFIED — FILE] |
| Statistical nature | 95% **credible** intervals: 2.5th and 97.5th percentiles of the posterior distribution of the Bayesian model | [VERIFIED — SOURCE] |
| Plain-language meaning | Given the data and the model, the true value is very likely (95%) to lie between the two bounds | [RECOMMENDATION] wording, to align in METHODOLOGY.md |
| Asymmetry | Bounds are not necessarily symmetric around the estimate; they must be displayed as published, not as "± x" | [RECOMMENDATION] |
| Point estimate | The central value is the **posterior mean** | [CONFIRMED BY NCD-RisC, 22 Dec 2026] — PV-10 |
| Consistency check | Lower ≤ estimate ≤ upper in every row of all files | [VERIFIED — FILE] (0 violations) |

---

## 10. Crude versus age-standardised estimates

### 10.1 Definitions

| | Crude (CRUDE file) | Age-standardised (STD file) |
|---|---|---|
| What it answers | "What proportion of this country's adults actually have diabetes, given its real age structure?" | "What would the proportion be if this country had a standard age structure?" |
| Age weighting | The country's own population age distribution | The **WHO standard population** weights [VERIFIED — SOURCE] |
| Best used for | Describing the real situation and burden in one country at one time | **Comparing** countries, or one country over time, without the effect of different age structures |
| Influenced by population ageing | Yes | No (by design) |

For the treatment indicator, NCD-RisC's age-standardisation multiplies the WHO standard weights by age-specific diabetes prevalence, because the denominator is people with diabetes [VERIFIED — SOURCE].

### 10.2 Why the difference matters for Africa

Diabetes prevalence generally increases with age (well established; the AGE file ranges from about 0.1% to 78% across age groups worldwide, and the African pattern will be described during EDA). Many African countries have young populations. Their crude prevalence can therefore be lower than their age-standardised prevalence, and comparing crude values between a young and an older population would mix up "more diabetes" with "older population".

**Illustration from the files (not an African country)** [VERIFIED — FILE]: Afghanistan, men, 1990 — crude prevalence 7.66%, age-standardised 10.22%.

### 10.3 Rules for DIA

| Rule | Status |
|---|---|
| Age-standardised is the default for comparisons between countries and over time | [APPROVED] FR-IND-03 |
| Crude estimates are available with an explanation of when to use them | [APPROVED] FR-IND-03 |
| Crude and age-standardised values are never mixed in the same comparison chart without explicit labelling | [RECOMMENDATION] |
| Every view states which type it shows | [APPROVED] FR-GEN-05 |

The population data needed to recompute crude values from age-specific ones are **not** in the files. DIA does not recompute either type; it displays the published values (FR-DATA-04).

---

## 11. Missing-value conventions

### 11.1 In the raw files [VERIFIED — FILE]

| File | Empty cells | Text codes | Where |
|---|---|---|---|
| STD | 0 | none | — |
| CRUDE | 0 | none | — |
| AGE | 0 | `"NA"`: 39,600 cells in each of the 3 treatment columns | Exactly the age groups `18-19`, `20-24`, `25-29` (3 × 13,200 rows), simultaneously in all three treatment columns |

Prevalence columns are never missing in any file. pandas reads `"NA"` as missing by default.

### 11.2 Meaning of the missing values

The `"NA"` values are **structural**: treatment is not estimated below age 30 by design (§9.2). They are "**not applicable**", not "data not available".

### 11.3 Conventions for DIA [RECOMMENDATION]

| Situation | In processed data | In the interface | In downloads |
|---|---|---|---|
| Not applicable (treatment, ages 18–29) | Missing (empty) | Not shown in treatment age charts; a note explains that treatment is estimated from age 30 | Empty cell, explained in the metadata |
| Not available (no estimate published) | Missing (empty) | "No estimate available" (FR-GEN-07) | Empty cell, explained in the metadata |
| Any case | Never replaced by 0, an average or an interpolated value | — | — |

Currently no "not available" case exists in the 54-country scope; the convention is defined so that the pipeline handles it correctly if a future version of the data contains gaps.

---

## 12. Data quality considerations

### 12.1 Technical quality — results of the inspection [VERIFIED — FILE]

| Check | Result |
|---|---|
| Encoding and format | Clean UTF-8, ASCII only, consistent across files |
| Empty cells | 0 in all files |
| Unexpected text in numeric columns | None |
| Duplicate keys (`ISO`, `Sex`, `Year`, `Age`) | 0 |
| Fully duplicated rows | 0 |
| Interval consistency (lower ≤ estimate ≤ upper) | 0 violations |
| Panel completeness | Complete: every country × sex × year (× age group) present |
| Values within [0, 1] | Yes |
| Coverage of 54 states | 54 / 54 in all files |

The files are technically clean. These checks must nevertheless be **re-run automatically** by the preparation pipeline (FR-DATA-05), so that a corrupted or replaced file is detected.

### 12.2 Scientific quality — what the checks cannot show

| Consideration | Implication for DIA | Status |
|---|---|---|
| Values are **model outputs**, not survey results | Always call them "estimates"; never "data collected in country X in year Y" | [VERIFIED — SOURCE] |
| Data density is low in sub-Saharan Africa (about 1.8 studies per country on average) | Many African estimates depend partly on other countries; uncertainty is wider | [VERIFIED — SOURCE] |
| Some countries had no data at all (25 worldwide) | Which African ones must be identified and flagged | [PENDING VERIFICATION] — PV-7 |
| Intervals vary in width between countries | Wide intervals must stay visible; rankings require caution (FR-EXP-07) | [VERIFIED — FILE] (ranges); rule [APPROVED] |
| Year-to-year values are produced by a smoothed model | Series are smooth by construction; avoid interpreting small annual changes or apparent turning points | [VERIFIED — SOURCE] |
| Excess precision in raw values | Round for display only | [RECOMMENDATION] |

---

## 13. Relationships between the datasets

### 13.1 Shared structure [VERIFIED — FILE]

All three files share the **same 200 ISO codes, the same names, the same 33 years, the same two sexes**, and therefore the same 13,200 (`ISO`, `Sex`, `Year`) combinations.

```
STD    : 1 row per (ISO, Sex, Year)               Age = "Age-standardised"
CRUDE  : 1 row per (ISO, Sex, Year)               Age = "Crude"
AGE    : 15 rows per (ISO, Sex, Year)             Age = age group
                         │
                         └── shared key: (ISO, Sex, Year)
```

### 13.2 Differences to handle

| Difference | Consequence |
|---|---|
| The `Age` column means "estimate type" in STD/CRUDE and "age group" in AGE | It must be split into two separate fields during preparation |
| Indicator column names differ (AGE has no "(18+ years)" / "(30+ years)" suffix) | Columns must be renamed to common names before combining files; the age range is then carried by the age-group or estimate-type field, never lost |
| STD and CRUDE can be stacked (same columns); AGE has a finer level of detail | Keep AGE in a separate table rather than forcing it into the same one |

### 13.3 Logical relationships

| Relationship | Can DIA use or check it? |
|---|---|
| CRUDE = age-specific prevalences weighted by the country's population by age | No: national population by age is not in the files. DIA does not recompute crude values |
| STD = age-specific prevalences weighted by WHO standard weights | Not used. DIA displays published STD values (FR-DATA-04). An approximate recomputation could serve as an optional consistency check only if METHODOLOGY.md justifies it |
| Prevalence 18+ vs treatment 30+ | Different age bases: never combine them in a single calculation (e.g. "treated adults") |

---

## 14. Data preparation considerations

This section lists **what** preparation must achieve. The **how** (code, files, functions) belongs to TECHNICAL_ARCHITECTURE.md and the statistical rules to METHODOLOGY.md.

### 14.1 Required preparation steps

| # | Step | Reason |
|---|---|---|
| P-1 | Verify file fingerprints (if recorded) and re-run the quality checks of §12.1 | Detect changed or corrupted inputs |
| P-2 | Read the AGE CSV directly from the ZIP, recognising `"NA"` as missing | Keep `data/raw/` unchanged; handle structural missing values |
| P-3 | Filter to the 54 ISO3 codes of the reference table | Apply the approved scope |
| P-4 | Rename columns to short, consistent, code-friendly names (e.g. `prevalence`, `prevalence_lower`, `prevalence_upper`, `treated`, `treated_lower`, `treated_upper`) | Harmonise STD/CRUDE and AGE; avoid long names with spaces |
| P-5 | Split `Age` into `estimate_type` (`age_standardised`, `crude`, `age_specific`) and `age_group` | Remove the double meaning of `Age` |
| P-6 | Normalise `Sex` to `women` / `men` | Consistent keys for translation and filtering |
| P-7 | Set the explicit order of the 15 age groups | Correct sorting in charts and tables |
| P-8 | Join the reference table (M49 sub-region, display names) on ISO3 | Sub-regional grouping and multilingual names |
| P-9 | Keep values as proportions 0–1; never round stored values | Precision and single conversion point |
| P-10 | Check that every processed value equals its raw value (FR-DATA-05) | Prove that preparation changed nothing in the estimates |
| P-11 | Write outputs to `data/processed/` with a record of the source files used | Traceability |

### 14.2 Processed tables [APPROVED] 18 Dec 2026

Two tables, in "semi-long" format (one row per combination, indicators as columns):

**Table 1 — `country_estimates`** (STD + CRUDE stacked)

| Column | Type | Description |
|---|---|---|
| `iso3` | text | ISO3 code |
| `m49_subregion_key` | text | e.g. `northern_africa` |
| `sex` | text | `women` / `men` |
| `year` | integer | 1990–2022 |
| `estimate_type` | text | `age_standardised` / `crude` |
| `prevalence`, `prevalence_lower`, `prevalence_upper` | decimal 0–1 | Prevalence 18+ and its 95% credible interval |
| `treated`, `treated_lower`, `treated_upper` | decimal 0–1 | Treated proportion among people with diabetes 30+ and its interval |

Expected size: 54 × 2 × 33 × 2 = **7,128 rows**.

**Table 2 — `age_specific_estimates`**

Same columns, with `age_group` (15 ordered values) instead of `estimate_type`. Treatment columns empty for ages 18–29.

Expected size: 54 × 2 × 33 × 15 = **53,460 rows**.

**Why this format?** It mirrors the raw files (easy to verify against them), keeps an estimate next to its bounds, and stays small enough to load in memory without a database (assumption A-6 of Document 1 is consistent with these sizes). A fully "long" format (one row per indicator) is an alternative; TECHNICAL_ARCHITECTURE.md may revisit the choice.

Display names are **not** stored in these tables; they come from the reference table at display time, in the selected language.

### 14.3 What preparation must never do

- Modify, rename, move or extract files in `data/raw/`.
- Fill, interpolate or smooth any value.
- Compute a combined women + men value (FR-GEN-10).
- Compute regional prevalence (D-3; not in V1.0).
- Round stored values.

---

## 15. Dataset limitations

| # | Limitation | Consequence for DIA |
|---|---|---|
| L-1 | Modelled estimates, not observed measurements | Use "estimated"; explain the model in About the Data |
| L-2 | Uneven survey coverage; some countries without any survey (PV-7) | Flag countries with no or little data where known; show intervals |
| L-3 | No combined-sex estimate | Women and men always shown separately (FR-GEN-10) |
| L-4 | No population counts | No regional prevalence, no number of people with diabetes, no recomputation of crude values |
| L-5 | Only two indicators: prevalence (18+) and treatment (30+) | No diagnosis, control, complications, mortality or cost indicators (FR-IND-06) |
| L-6 | Treatment = medication use only | Does not measure glycaemic control or quality of care |
| L-7 | No distinction between type 1 and type 2 diabetes | State it in definitions |
| L-8 | National level only | No sub-national or urban/rural analysis |
| L-9 | Ends in 2022 | Never describe 2022 as "current" |
| L-10 | Different age bases (18+ vs 30+) | Never combine the two indicators in one calculation |
| L-11 | South Sudan before its formation: estimates apply to an equivalent territory. Border treatment for Sudan before 2011 unclear (PV-8) | State the South Sudan fact; no claim about Sudan |
| L-12 | Data allowed for academic, non-commercial use only (PV-6) | Attribution and non-commercial notice next to the data and in every download |

---

## 16. Pending verifications and open items

### 16.1 Resolved by the 18 Dec 2026 inspection

| ID (Document 1) | Item | Result |
|---|---|---|
| PV-1 | Year range, `Sex` and `Age` values | 1990–2022; Men/Women; see §3 and §8 |
| PV-2 | Entities are countries only | Yes, 200 countries/territories |
| PV-3 | Coverage of the 54 states | 54/54 in all files |
| PV-4 | Structure of the AGE file | 15 age groups, same indicators, §3.2 |
| PV-5 | Missing-value conventions | `"NA"` only, structural, §11 |
| A-1 | No combined-sex rows | Confirmed |
| A-2 | AGE file = prevalence by age group and sex, same countries/years | Confirmed (also contains treatment from 30–34) |
| A-3 | All 54 states present | Confirmed |
| PV-11 | Download date | 18 Dec 2026 (owner) |
| PV-12 | SHA-256 fingerprints | Recorded in §1.3 |
| PV-9 | Temporal smoothing | Smooth non-linear trends by design (appendix), §7 |
| PV-6 | Terms of use and redistribution | Resolved 22 Dec 2026: academic, non-commercial use only, with the required attribution, §1.2 |
| PV-8 | South Sudan before its formation | Resolved 22 Dec 2026: equivalent territory, §6.4 (Sudan still pending) |
| PV-10 | Central value | Resolved 22 Dec 2026: posterior mean |

### 16.2 Still pending

| ID | Item | How to resolve |
|---|---|---|
| PV-7 | African countries with no input data — provisional list in §6.2 (9 countries + Djibouti uncertain), to confirm | Appendix Figure 1, "Number of data sources used in this analysis, by country" (appendix p. 74, about page 76 in a PDF viewer; read visually), cross-checked with Appendix Table 1 "Data sources used in the analysis" (appendix p. 49): https://pmc.ncbi.nlm.nih.gov/articles/instance/7616842/bin/EMS200082-supplement-Appendix.pdf |
| PV-8 (Sudan only) | Border treatment for Sudan before 2011 | Paper appendix or NCD-RisC |

---

## 17. References

- NCD Risk Factor Collaboration (NCD-RisC). Worldwide trends in diabetes prevalence and treatment from 1990 to 2022: a pooled analysis of 1108 population-representative studies with 141 million participants. *The Lancet*. 2024;404(10467):2077–2093. https://doi.org/10.1016/S0140-6736(24)02317-1. Open access: https://pmc.ncbi.nlm.nih.gov/articles/PMC7616842
- NCD-RisC diabetes data downloads: https://ncdrisc.org/data-downloads-diabetes.html
- NCD-RisC, code and input data for the 2024 diabetes analysis, Zenodo: https://zenodo.org/records/13987398
- United Nations Statistics Division, M49 standard: https://unstats.un.org/unsd/methodology/m49/
- Local inspection report `data_inspection_ncd_risc.md`, 18 Dec 2026 (project owner).

---

*End of DATA_DICTIONARY.md v1.2 — validated 18 Dec 2026, updated 21 and 22 Dec 2026.*

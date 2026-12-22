# I18N_GUIDELINES.md — Diabetes Insights Africa (DIA)

| Field | Value |
|---|---|
| Document | 6 of 8 — Internationalisation and Localisation Guidelines |
| Version | 1.2 (v1.0 validated 21 Dec 2026; v1.1 = folder location from TECHNICAL_ARCHITECTURE.md TA-8; v1.2 = rounding rule reference from ACCEPTANCE_CRITERIA.md; v1.3 = official Arabic name of Northern Africa, 22 Dec 2026) |
| Date | 2026-12-21 |
| Owner | Stay (project owner) |
| Status | **Validated by the project owner on 21 Dec 2026** |
| Depends on | PROJECT_REQUIREMENTS.md v1.0 (FR-I18N-01…07, D-1, D-6), DATA_DICTIONARY.md v1.0, METHODOLOGY.md v1.0, UX_UI_GUIDELINES.md v1.0 (§5, §18), PAGE_SPECIFICATIONS.md v1.0 |

---

## 0. How to read this document

### 0.1 Purpose

This document defines how DIA is built **once** and displayed **in three languages**: how texts are stored, named, translated, formatted, tested and kept consistent; how Arabic is supported as a complete right-to-left (RTL) interface; and which language is used in downloaded files.

Two terms used throughout:

| Term | Meaning |
|---|---|
| **Internationalisation (i18n)** | Designing the application so that it *can* work in any language: no text in the code, direction-aware layout, locale-aware formatting |
| **Localisation (l10n)** | Providing the actual content for one language: translations, formats, country names |

### 0.2 Labels

**[APPROVED]**, **[RECOMMENDATION]**, **[PENDING VERIFICATION]** (mainly Streamlit feasibility, confirmed in TECHNICAL_ARCHITECTURE.md), **[FUTURE]**.

### 0.3 Delivery model [APPROVED — D-1, D-6]

| Release | Languages | Condition |
|---|---|---|
| V1.0 (~27 Dec 2026) | English, French — complete | Architecture already RTL-ready and Arabic-ready |
| V1.1 | Arabic — complete, RTL | Arabic health terminology reviewed by an Arabic-speaking reviewer |

---

## 1. Supported languages

| Language | Code | Script / direction | Typeface | Status |
|---|---|---|---|---|
| English | `en` | Latin, LTR | Inter | V1.0 — **source language** |
| French | `fr` | Latin, LTR | Inter | V1.0 |
| Arabic | `ar` | Arabic, **RTL** | Noto Sans Arabic | V1.1 |

### 1.1 Source language [RECOMMENDATION]

**English is the source language**: every text is written first in English, then translated. Reasons: (1) the project's code and documentation are in English ([APPROVED]); (2) the NCD-RisC source and its terminology are in English, so translations start from the original scientific wording; (3) a single source avoids FR and AR drifting apart.

### 1.2 Regional variants

DIA uses one variant per language: international French (not specific to France or a single African country) and Modern Standard Arabic. No regional variants in V1 [RECOMMENDATION].

---

## 2. Language-selection behaviour

| # | Rule | Status |
|---|---|---|
| LS-1 | A language selector is visible on every section, including on mobile (UX §10.2) | [APPROVED] FR-I18N-01 |
| LS-2 | Languages are listed by their own name: **English · Français · العربية** (never "Arabic" in an English list) | [RECOMMENDATION] |
| LS-3 | First visit: the browser's language is used if supported (`fr…` → French; `ar…` → Arabic once V1.1 is released; otherwise English). Streamlit exposes the browser locale through `st.context.locale` (Streamlit documentation) | [RECOMMENDATION]; behaviour [PENDING VERIFICATION] in Doc 7 |
| LS-4 | The chosen language is kept for the whole visit, across all sections | [APPROVED] FR-I18N-06 |
| LS-5 | Changing language keeps every other selection (country, year, sex, sub-view) | [RECOMMENDATION] |
| LS-6 | If shareable links are implemented (FR-GEN-09, Could), the language is part of the link (e.g. `?lang=fr`) | [RECOMMENDATION] |
| LS-7 | Until V1.1, the Arabic option is **hidden** (not shown as "coming soon"), so no user meets a half-translated interface | **[APPROVED 21 Dec 2026 — I-8]** |

DIA has no user accounts (NFR-12), so the language is not remembered between visits beyond what the browser locale and shareable link provide.

---

## 3. Translation management architecture

### 3.1 Principles [APPROVED — FR-I18N-04]

1. **No interface text in the code.** Every visible string is retrieved by a key.
2. **One source of truth per kind of text** (see §3.2).
3. **No duplicated text**: a label used in five places is one key used five times.
4. **No concatenated fragments**: word order differs between languages, so a sentence is always one complete template with named placeholders (§5.4).

### 3.2 Four kinds of text, four sources [RECOMMENDATION]

| Kind of text | Example | Source |
|---|---|---|
| Short interface strings | Navigation labels, buttons, filter labels, messages, chart titles and axes | Translation files, one per language (§4) |
| Long editorial texts | About the Data sub-sections, "Where do DIA's figures come from?" | One Markdown file per text and language (§4) |
| Country and sub-region names | "Cameroon", "Cameroun", "الكاميرون" | The `countries_africa` reference table (DD §6.3), not the translation files |
| Data values | Estimates, intervals, years | Processed data, formatted at display time by the formatting rules (§9) |

### 3.3 How a text reaches the screen

```
page code  ──asks for──►  key "explore.map.title" + parameters {sex, year}
                                    │
                active language ────┤
                                    ▼
                    translation file of that language
                                    │
                                    ▼
          template "Estimated diabetes prevalence, {sex}, {year}"
                                    │
     parameters formatted for the active language (§9)
                                    ▼
             "Estimated diabetes prevalence, women, 2022"
```

A single helper function (name and code defined in TECHNICAL_ARCHITECTURE.md) performs this lookup everywhere.

---

## 4. Translation file organisation [RECOMMENDATION]

```
i18n/                ← at the repository root (v1.1, TECHNICAL_ARCHITECTURE.md §5, TA-8)
├── en.json          ← source strings (complete)
├── fr.json          ← French strings (complete in V1.0)
├── ar.json          ← Arabic strings (complete in V1.1)
├── glossary.csv     ← terminology table (§6), one row per term, columns en/fr/ar/status
└── content/
    ├── en/
    │   ├── about_sources.md
    │   ├── about_indicators.md
    │   └── …
    ├── fr/ …
    └── ar/ …
```

| Choice | Reason |
|---|---|
| **JSON** for short strings | Read by Python's standard library (no new dependency); simple key–value structure; easy to compare between languages |
| **Markdown** for long texts | Readable and editable by translators and reviewers without touching code; Streamlit displays Markdown natively |
| **One file per language** | A translator works on one file; completeness is checked by comparing files |
| Country names in the **reference table** | One row per country with all languages; avoids 54 × 3 keys spread elsewhere (DD §6.3) |

Final folder location confirmed in TECHNICAL_ARCHITECTURE.md §5 (TA-8, approved 21 Dec 2026): translation content in `i18n/` at the repository root; the lookup and formatting code in the `dia/i18n/` package. *(v1.1: replaces the provisional `app/i18n/`.)*

---

## 5. Translation keys and naming conventions

### 5.1 Key structure [RECOMMENDATION]

`<section>.<area>.<element>[.<variant>]`, lower-case, words separated by underscores, segments by dots.

| Prefix | Used for | Examples |
|---|---|---|
| `common.` | Strings shared by all sections | `common.sex.women`, `common.sex.men`, `common.button.download_csv` |
| `nav.` | Main navigation | `nav.overview`, `nav.explore`, `nav.trends`, `nav.downloads`, `nav.about` |
| `indicator.` | Indicator names and definitions | `indicator.prevalence.name`, `indicator.prevalence.short`, `indicator.prevalence.definition` |
| `estimate_type.` | Crude / age-standardised | `estimate_type.age_standardised.name`, `estimate_type.crude.help` |
| `overview.`, `explore.`, `trends.`, `downloads.`, `about.` | Section-specific strings | `explore.map.title`, `explore.compare.limit_reached` |
| `chart.` | Reusable chart parts | `chart.source_line`, `chart.axis.prevalence_pct`, `chart.how_to_read.title` |
| `msg.` | Empty, loading and error states | `msg.empty.select_country`, `msg.error.data_loading` |
| `format.` | Formatting patterns that differ by language | `format.interval`, `format.pp_change` |
| `meta.` | Text in download metadata | `meta.citation_label`, `meta.missing_values_note` |

### 5.2 Rules

| # | Rule |
|---|---|
| K-1 | Keys describe **meaning**, never the English wording (`msg.empty.select_country`, not `select_a_country_to_see_its_profile`) |
| K-2 | Keys are never translated, renamed or reused for another meaning |
| K-3 | Every key exists in every released language (§14) |
| K-4 | A string that is visually the same in English but used in two contexts gets two keys if another language may need different words (e.g. "Download" as button vs as section name) |
| K-5 | Strings contain no HTML; light Markdown (bold, links) only where needed |

### 5.3 Placeholders

Named placeholders in braces: `{country}`, `{sex}`, `{year}`, `{start}`, `{end}`, `{value}`, `{lower}`, `{upper}`, `{n}`.

- Every translation of a template contains **exactly the same placeholders** as the English source (automatically tested, §15).
- Values are formatted *before* insertion (§9), so translators never handle numbers.

### 5.4 No concatenation — example

Wrong (three fragments glued together; impossible to reorder in French or Arabic):

```
t("chart.title_part1") + country + t("chart.title_part2") + year
```

Right (one template per language):

```
en: "Estimated prevalence in {country}, {year}"
fr: "Prévalence estimée au/en {country}, {year}"   ← see §5.6
ar: "معدل الانتشار المقدّر في {country}، {year}"
```

### 5.5 Plurals [RECOMMENDATION]

Arabic has six plural forms (zero, one, two, few, many, other) and French two. To keep the system simple and correct, **DIA avoids count-dependent sentences** and uses label forms instead:

| Avoid | Use |
|---|---|
| "12 countries" / "1 country" | "Countries: 12" / "Pays : 12" / "عدد البلدان: 12" |

If a count-dependent sentence becomes unavoidable, the key takes CLDR plural categories (`.one`, `.other`, and for Arabic also `.zero`, `.two`, `.few`, `.many`), and the rule is documented in TECHNICAL_ARCHITECTURE.md.

### 5.6 Grammatical agreement

French and Arabic vary words with gender and with the country name ("au Cameroun", "en Côte d'Ivoire", "aux Comores"). Templates therefore avoid putting a preposition directly before `{country}`:

| Avoid | Use |
|---|---|
| "Prévalence estimée au {country}" | "Prévalence estimée — {country}" or "{country} : prévalence estimée" |

The same applies to sex: "{sex}" is inserted as a label ("Femmes"), not inside a sentence that would require agreement.

---

## 6. Terminology consistency

### 6.1 Principle

A scientific concept has **one name per language**, used everywhere (interface, charts, downloads, PDF, About the Data). The glossary below is the reference; it is stored as `glossary.csv` so that it can be checked automatically.

### 6.2 Core glossary [RECOMMENDATION]

French terms: proposed, to be validated by the project owner. **Arabic terms: proposed only; every Arabic term must be validated by the Arabic reviewer before V1.1** (D-6).

| English (source) | French | Arabic (to be reviewed) |
|---|---|---|
| Diabetes | Diabète | داء السكري |
| Prevalence of diabetes | Prévalence du diabète | معدل انتشار داء السكري |
| Estimate / estimated | Estimation / estimé(e) | تقدير / مُقدَّر |
| Modelled estimate | Estimation modélisée | تقدير مستند إلى نموذج إحصائي |
| Age-standardised | Standardisé(e) sur l'âge | معياري حسب العمر |
| Crude | Brut(e) | خام |
| 95% uncertainty interval | Intervalle d'incertitude à 95 % | فترة عدم اليقين 95% |
| Proportion of people with diabetes who were treated | Proportion de personnes diabétiques traitées | نسبة المصابين بداء السكري الذين يتلقون العلاج |
| Women / Men | Femmes / Hommes | النساء / الرجال |
| Adults aged 18 and over | Adultes de 18 ans et plus | البالغون بعمر 18 سنة فأكثر |
| People aged 30 and over | Personnes de 30 ans et plus | الأشخاص بعمر 30 سنة فأكثر |
| Age group | Groupe d'âge | الفئة العمرية |
| Percentage points | Points de pourcentage | نقاط مئوية |
| Median of country estimates | Médiane des estimations nationales | وسيط التقديرات الوطنية |
| Sub-region | Sous-région | منطقة فرعية |
| Country profile | Fiche pays | ملف البلد |
| No estimate available | Aucune estimation disponible | لا يتوفر تقدير |
| No survey data available to NCD-RisC | Aucune donnée d'enquête disponible pour NCD-RisC | لا تتوفر بيانات مسوح لدى NCD-RisC |
| The uncertainty intervals overlap | Les intervalles d'incertitude se chevauchent | فترات عدم اليقين متداخلة |
| The uncertainty intervals do not overlap | Les intervalles d'incertitude ne se chevauchent pas | فترات عدم اليقين غير متداخلة |
| Overview | Vue d'ensemble | نظرة عامة |
| Explore Africa | Explorer l'Afrique | استكشاف أفريقيا |
| Trends & Demographics | Tendances et démographie | الاتجاهات والتركيبة السكانية |
| Download Center | Centre de téléchargement | مركز التنزيل |
| About the Data | À propos des données | حول البيانات |

### 6.3 Terms that are never translated

`NCD-RisC`, `DIA`, `ISO3`, `UN M49`, *The Lancet*, `CSV`, `PNG`, `PDF`. In Arabic text they keep their Latin form and are isolated for correct direction (§10).

### 6.4 Forbidden terms (all languages)

From METHODOLOGY.md §14.1, translated: "significant / significatif / دال إحصائياً", "risk of an individual / risque individuel / خطر فردي", "African prevalence / prévalence africaine / معدل الانتشار في أفريقيا", "current / today" used for 2022. The automated check of §15 searches the translation files for them.

### 6.5 Translation workflow [RECOMMENDATION]

| Step | Who | Output |
|---|---|---|
| 1 | Written in English | `en.json`, `content/en/` |
| 2 | Translated into French | Project owner (French speaker), assisted if needed |
| 3 | Arabic draft | Machine-assisted draft, marked "unreviewed" |
| 4 | Arabic review | Arabic-speaking reviewer: terminology, grammar, tone, health terms |
| 5 | Sign-off | Reviewer's approval recorded (name optional, date) before V1.1 |

Machine translation alone is never published for health terminology (NFR-01).

---

## 7. Arabic RTL support

UX_UI_GUIDELINES.md §18 defines what RTL must look like. This section defines how the i18n system supports it.

| # | Requirement | Status |
|---|---|---|
| RTL-A | Each language declares its direction (`ltr` / `rtl`) in one place; the whole interface reads it from there | [RECOMMENDATION] |
| RTL-B | Layout uses direction-neutral notions ("start" / "end" instead of "left" / "right") wherever DIA controls the styling | [RECOMMENDATION] |
| RTL-C | When Arabic is active, the page direction is set to RTL and the page language to `ar` (for screen readers) | [APPROVED] UX AC-4; Streamlit feasibility [PENDING VERIFICATION]: Streamlit has no documented RTL mode, and community discussions ask how to change the page `lang` attribute, which suggests it is not configurable natively; Doc 7 will test custom styling or a component |
| RTL-D | Charts: interface elements are mirrored, but **time axes stay chronological from left to right** (1990 → 2022) | [APPROVED] U-12, to be tested |
| RTL-E | Maps are never mirrored | [APPROVED] UX RTL-7 |
| RTL-F | Streamlit's built-in widget texts (e.g. placeholder "Choose an option") may remain in English unless DIA sets them explicitly; every such text that DIA can set must be set from the translation files | [PENDING VERIFICATION] |

---

## 8. Typography requirements

| Language | Font stack | Line height | Notes |
|---|---|---|---|
| en, fr | Inter → system sans-serif | 1.5 | French accents and characters (é, è, ç, œ, « », non-breaking spaces) must render correctly |
| ar | Noto Sans Arabic → Inter (for Latin fragments) → system sans-serif | ~1.7 | No italics, no letter-spacing, no uppercase transforms; size possibly slightly larger, confirmed by visual test (UX RTL-3, RTL-4) |

The font stack for Arabic includes Inter so that Latin fragments (e.g. "NCD-RisC") look consistent with the Latin interface.

---

## 9. Number and date formatting

### 9.1 Principle

Values are stored as proportions (DD §5) and formatted **only at display or export**, by one formatting function per type, using the active language. Formatting is done in Python by DIA, not left to each chart library, so that the same value looks identical in cards, tables, tooltips, charts and PDFs [RECOMMENDATION].

### 9.2 Formats [RECOMMENDATION]

| Value | English | French | Arabic (V1.1) |
|---|---|---|---|
| Percentage | 12.4% | 12,4 % (narrow non-breaking space before %) | 12.4% (see I-3) |
| Interval | 12.4% (9.1–16.2) | 12,4 % (9,1–16,2) | 12.4% (9.1–16.2), direction-isolated |
| Change | +2.1 percentage points | +2,1 points de pourcentage | +2.1 نقطة مئوية |
| Year | 2022 | 2022 | 2022 |
| Period | 1990–2022 | 1990–2022 | 1990–2022 (chronological) |
| Count | 54 | 54 | 54 |
| Full date (metadata, footer) | 18 December 2026 | 18 décembre 2026 | 18 ديسمبر 2026 (month name to be validated by the reviewer) |
| Date in file names and machine fields | 2026-12-18 (ISO 8601) | same | same |

The values above illustrate formats only; they are not DIA results.

Rules:

- **Years are never formatted with a thousands separator** ("2022", never "2 022" or "2,022"). This is a common error when French number formatting is applied blindly.
- One decimal for percentages and percentage points (UX §2.1), rounded half away from zero; differences computed from unrounded values (ACCEPTANCE_CRITERIA.md §2.3, NC-1 to NC-3, approved 21 Dec 2026 — v1.2).
- The minus sign is a true minus (−), not a hyphen, in displayed changes.
- Intervals use an en dash (–) between bounds.

### 9.3 Digits in Arabic (decision I-3) [RECOMMENDATION]

| Option | For | Against |
|---|---|---|
| **Western digits 0–9** | Standard in North African countries (Algeria, Morocco, Tunisia, Libya, Mauritania), consistent with charts, map legends, downloads and the source data; avoids mixed digit systems | Less traditional in Egypt, Sudan and the Middle East |
| Eastern Arabic digits ٠–٩ | Traditional in Egypt, Sudan, Middle East | Requires converting every number in charts and tooltips; risk of mixing both systems |

Recommendation: **Western digits (0–9) in the Arabic interface**, with "." as decimal separator and "%" as percent sign, applied everywhere.

### 9.4 Chart libraries

Plotly's own number formatting (axis ticks) must follow the same conventions: decimal comma for French axes, no grouping for years. How this is configured is defined in TECHNICAL_ARCHITECTURE.md.

---

## 10. Mixed-direction text handling (Arabic)

Arabic sentences often contain Latin text and numbers ("NCD-RisC", "ISO3", "12.4% (9.1–16.2)"). Without care, the display order can break (e.g. the interval's brackets jump to the wrong side).

| # | Rule | Status |
|---|---|---|
| BD-1 | Every inserted value (placeholder) is **direction-isolated**, so it is displayed as one block in its own direction (Unicode isolation marks or an equivalent HTML element) | [RECOMMENDATION] |
| BD-2 | Intervals, percentages and ranges are inserted as one formatted value, never as several placeholders | [RECOMMENDATION] |
| BD-3 | Latin acronyms (NCD-RisC, ISO3, M49) are isolated the same way | [RECOMMENDATION] |
| BD-4 | Arabic punctuation (، ؛ ؟) is used inside Arabic text; Latin punctuation inside Latin fragments | [RECOMMENDATION] |
| BD-5 | Every Arabic string with mixed content is visually checked (§15, test T-6) | [RECOMMENDATION] |

---

## 11. Chart labels and legends

| # | Rule |
|---|---|
| CL-1 | Every chart text comes from the translation files: title, subtitle, axis titles, legend names, tooltip labels, source line, "How to read this chart", data-table headers |
| CL-2 | Tooltip values use DIA's formatting functions (§9), passed to the chart as ready-made text |
| CL-3 | Series names "Women" / "Men" use the glossary terms in every language; colours and markers do not change with language (UX CR-3) |
| CL-4 | In Arabic: titles and legends aligned to the right; time axes left to right (RTL-D); y-axis position to be confirmed by visual test |
| CL-5 | Chart fonts follow the language (§8) |
| CL-6 | Exported PNG charts are in the active language (§13) |
| CL-7 | Age-group labels are localised for display only ("85plus" → "85+", "85 ans et +", "85+ سنة"); the underlying code never changes |

---

## 12. Map labels and country names

### 12.1 Country names [APPROVED principle — FR-I18N-05; details RECOMMENDATION]

| # | Rule |
|---|---|
| CN-1 | Country names come from the **official United Nations names** in English, French and Arabic (UN M49 standard, which publishes its tables in the six UN languages) |
| CN-2 | The NCD-RisC spelling (`name_source`) is kept only for traceability, never displayed |
| CN-3 | Some official names are long ("United Republic of Tanzania", "Democratic Republic of the Congo"). The reference table therefore holds **two names per language**: an **official name** (About the Data coverage table, downloads, PDF) and a **short name** (charts, map tooltips, lists), e.g. "Tanzania", "DR Congo" (decision I-4) |
| CN-4 | Short names are DIA conventions, listed in the reference table and reviewed once; they must remain unambiguous ("Congo" vs "DR Congo") |
| CN-5 | Search accepts the official name, the short name (active language), and the ISO3 code; French search ignores accents ("Cote d'Ivoire" finds "Côte d'Ivoire") |
| CN-6 | Sorting of country lists follows the active language's alphabet (Arabic lists sorted in Arabic order) |

> **Impact on DATA_DICTIONARY.md (validated).** Decision I-4 adds three columns (`name_short_en`, `name_short_fr`, `name_short_ar`) to the reference table defined in DD §6.3. If approved, DD §6.3 needs a minor update (v1.1), with no effect on the estimates.

### 12.2 Sub-region names

| M49 code | English (official M49) | French (official M49) | Arabic (official M49) |
|---|---|---|---|
| 015 | Northern Africa | Afrique septentrionale | أفريقيا الشمالية |
| 011 | Western Africa | Afrique occidentale | غرب أفريقيا |
| 017 | Middle Africa | Afrique centrale | وسط أفريقيا |
| 014 | Eastern Africa | Afrique orientale | شرق أفريقيا |
| 018 | Southern Africa | Afrique australe | الجنوب الأفريقي |

The English, French and Arabic names above were checked against the official UNSD M49 tables on 22 Dec 2026 (https://unstats.un.org/unsd/methodology/m49/overview/). Only the Arabic name of Northern Africa needed a correction (v1.3).

**Decision I-5 — "Middle Africa" in English** **[APPROVED 21 Dec 2026]**: the official English M49 name "Middle Africa" is unfamiliar to many readers, while French already says "Afrique centrale". Display **"Central Africa"** in the English interface, with the note "UN M49 name: Middle Africa" in the About the Data coverage table and in downloads (which keep the M49 code and official name). This keeps the classification unmodified ([APPROVED] D-2) while using a familiar label.

### 12.3 Map

No country names are printed on the map itself (they would collide and complicate RTL); names appear in tooltips and in the companion list (UX §14). The legend, disclaimer and "no estimate" label are translated.

---

## 13. Language of downloaded resources (decision I-6, resolves FR-DL-06) [APPROVED 21 Dec 2026 — I-6]

| Resource | Language | Recommendation and reason |
|---|---|---|
| CSV data files — column names and codes | **English codes, identical in every language** (e.g. `iso3`, `sex` = `women`/`men`, `estimate_type`, `prevalence_pct`) | A file must be the same whatever the interface language, so analyses and citations are reproducible and code can read it |
| CSV — country name column | Official name in the active language, **plus** the ISO3 code | Human-readable without breaking reproducibility |
| Metadata file accompanying a CSV | Active language; the citation of the NCD-RisC paper stays in its original English | Users must understand the definitions and limitations |
| PNG charts | Active language | A chart is read by people |
| PDF country profile | Active language (FR/EN in V1.0, AR in V1.1) | [APPROVED] D-5 |
| File names | English, ASCII only, e.g. `dia_country_CMR_2026-12-18.csv` | Non-ASCII file names break on some systems |

**CSV technical format** **[APPROVED 21 Dec 2026 — I-7]**:

| Point | Recommendation | Reason |
|---|---|---|
| Encoding | **UTF-8 with byte-order mark (BOM)** | Without the BOM, Excel on Windows misreads accented and Arabic characters ("CÃ´te d'Ivoire") |
| Separator | Comma, with a note in the metadata explaining how to open the file in French-language Excel (which expects semicolons) | Comma is the international CSV standard and what analysis tools expect |
| Values | Percentages (value × 100), columns suffixed `_pct`, up to 4 decimals, unit stated in metadata (decision I-7) | Users of the Download Center (students, journalists) read percentages directly; the suffix prevents confusion with the 0–1 source scale. The processed tables used by the app keep proportions (DD §5) |
| Missing values | Empty cell, explained in metadata | [APPROVED] FR-DL-05 |

---

## 14. Missing-translation handling

| # | Rule | Status |
|---|---|---|
| MT-1 | A released language must have **100% of keys**; this is checked automatically before release (§15) | [RECOMMENDATION] |
| MT-2 | If a key is nevertheless missing at runtime, the English text is shown (never the raw key, never an empty space), and the event is logged for the developer | [RECOMMENDATION] |
| MT-3 | A language is only offered in the selector when complete (LS-7) | [RECOMMENDATION] |
| MT-4 | Long editorial texts (Markdown) follow the same rule: if missing in the active language, the English version is shown with a short note "This text is not yet available in your language" | [RECOMMENDATION] |
| MT-5 | Country names: all 54 must exist in every released language; this is a data validation check of the reference table | [RECOMMENDATION] |

---

## 15. Testing procedures

| # | Test | Type | When |
|---|---|---|---|
| T-1 | **Key parity**: every key of `en.json` exists in `fr.json` (and `ar.json` for V1.1), and no extra keys exist | Automated | Before each release |
| T-2 | **Placeholder parity**: each translation contains exactly the placeholders of the English source | Automated | Before each release |
| T-3 | **No hard-coded text**: a search of the page code for visible literal strings finds none outside the translation helper | Automated / review | Before each release |
| T-4 | **Glossary and forbidden terms**: glossary terms used consistently; forbidden terms (§6.4) absent | Automated search | Before each release |
| T-5 | **Formatting**: sample values formatted in each language match §9.2 (including years without separators) | Automated | Before each release |
| T-6 | **Visual check per language**: every section and sub-view viewed in each released language at desktop, tablet and mobile widths; text overflow, truncation and alignment noted | Manual checklist | Before each release |
| T-7 | **Text length**: French and Arabic strings are often longer than English; buttons, cards and navigation checked for overflow (T-6) | Manual | V1.0 (FR), V1.1 (AR) |
| T-8 | **RTL checklist**: mirrored layout, right-aligned text, isolated numbers and acronyms, chronological chart axes, unmirrored map, correct punctuation | Manual | V1.1 |
| T-9 | **Downloads**: CSV opened in Excel (Windows) and in Python shows correct accents and Arabic names; metadata in the right language; PNG and PDF in the right language | Manual | Before each release |
| T-10 | **Reviewer sign-off**: French reviewed by the project owner; Arabic reviewed and approved by the Arabic reviewer | Human | V1.0 (FR), V1.1 (AR) |

The exact acceptance thresholds for these tests are set in ACCEPTANCE_CRITERIA.md.

---

## 16. Decisions requiring approval

| ID | Question | Recommendation |
|---|---|---|
| I-1 | Source language | **[APPROVED 21 Dec 2026]** English (§1.1) |
| I-2 | Storage formats | **[APPROVED 21 Dec 2026]** JSON for short strings, Markdown for long texts, country names in the reference table (§3.2, §4) |
| I-3 | Digits in Arabic | **[APPROVED 21 Dec 2026]** Western digits 0–9 everywhere (§9.3) |
| I-4 | Official and short country names in the reference table (minor update to DD §6.3) | **[APPROVED 21 Dec 2026]** Yes (§12.1); DD updated to v1.1 |
| I-5 | English label for M49 "Middle Africa" | **[APPROVED 21 Dec 2026]** "Central Africa", with the official M49 name in About and downloads (§12.2) |
| I-6 | Language of downloads | **[APPROVED 21 Dec 2026]** English codes and column names; names, metadata, charts and PDF in the active language (§13) |
| I-7 | Values in downloaded CSV | **[APPROVED 21 Dec 2026]** Percentages with `_pct` suffix, UTF-8 with BOM, comma separator (§13) |
| I-8 | Arabic hidden until complete | **[APPROVED 21 Dec 2026]** Yes (LS-7) |
| I-9 | Avoid count-dependent sentences (plurals) | **[APPROVED 21 Dec 2026]** Yes (§5.5) |
| I-10 | French glossary terms (§6.2) | **[APPROVED 21 Dec 2026 — process]** French terms validated by the project owner, Arabic terms by the reviewer; the term-by-term review itself remains to be done |

---

## 17. References

- Streamlit documentation, `st.context` (browser locale): https://docs.streamlit.io/develop/api-reference/caching-and-state/st.context
- United Nations Statistics Division, M49 standard (available in Arabic, Chinese, English, French, Russian, Spanish): https://unstats.un.org/unsd/methodology/m49/
- Unicode Common Locale Data Repository (CLDR), plural rules and number formats: https://cldr.unicode.org/
- W3C, *Inline markup and bidirectional text in HTML*: https://www.w3.org/International/articles/inline-bidi-markup/
- UX_UI_GUIDELINES.md v1.0 §5, §18; METHODOLOGY.md v1.0 §14.1; DATA_DICTIONARY.md v1.0 §5, §6.3.

---

*End of I18N_GUIDELINES.md v1.3 — v1.0 validated 21 Dec 2026; v1.1 and v1.2 minor updates from TECHNICAL_ARCHITECTURE.md and ACCEPTANCE_CRITERIA.md; v1.3 official Arabic name of Northern Africa, 22 Dec 2026.*

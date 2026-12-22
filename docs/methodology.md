# METHODOLOGY.md — Diabetes Insights Africa (DIA)

| Field | Value |
|---|---|
| Document | 3 of 8 — Methodology |
| Version | 1.3 (v1.0 validated 18 Dec 2026; v1.1 = numerical conventions referenced from ACCEPTANCE_CRITERIA.md, 21 Dec 2026; v1.2 = posterior means and required attribution, v1.3 = map class thresholds recorded, 22 Dec 2026) |
| Date | 2026-12-18 |
| Owner | Stay (project owner) |
| Status | **Validated by the project owner on 18 Dec 2026** |
| Depends on | PROJECT_REQUIREMENTS.md v1.0, DATA_DICTIONARY.md v1.0 (both validated 18 Dec 2026) |

---

## 0. How to read this document

### 0.1 Purpose

This document defines **how DIA turns the NCD-RisC estimates into the numbers, comparisons and sentences that users see**, and which operations are scientifically allowed or forbidden. It does not describe code (TECHNICAL_ARCHITECTURE.md) or visual design (UX_UI_GUIDELINES.md).

It deliberately avoids repeating the data definitions of DATA_DICTIONARY.md; it refers to them by section (e.g. "DD §9").

### 0.2 Three kinds of statements

| Label | Meaning |
|---|---|
| **[ESTABLISHED — NCD-RisC]** | Methodology of the source; DIA cannot change it, only explain it. |
| **[APPROVED]** | DIA methodological decision already validated in Documents 1 or 2. |
| **[RECOMMENDATION]** | DIA methodological rule proposed here; requires approval. |
| **[PENDING VERIFICATION]** | Depends on a fact not yet confirmed. |
| **[FUTURE]** | Outside V1.0. |

### 0.3 Guiding principle

> DIA **describes** published estimates. It does not re-estimate, model, test or explain them. Every calculation DIA performs must be (1) arithmetically simple, (2) statistically justified for modelled estimates, and (3) visibly labelled.

---

## 1. The NCD-RisC data source

The source, its publication, its input data and its licence status are described in DATA_DICTIONARY.md §1. In summary [ESTABLISHED — NCD-RisC]:

- 1,108 population-based studies (1980–2022) with measured glucose and/or HbA1c, 141 million participants.
- Estimates for 200 countries and territories, 1990–2022, by sex, for adults.
- Two indicators: prevalence of diabetes (18+) and proportion of people with diabetes who were treated (30+).
- Results published in *The Lancet* (2024) and as downloadable CSV files, which are DIA's only data input in V1.

DIA's role is that of a **secondary user**: it selects, organises, explains and visualises; it never adds new estimates.

---

## 2. Nature of the modelled estimates

### 2.1 What a modelled estimate is [ESTABLISHED — NCD-RisC]

NCD-RisC does not simply average surveys. It uses a **Bayesian hierarchical model** that:

1. combines all available surveys for a country, adjusting for differences between them (e.g. which biomarker was measured, national vs sub-national coverage);
2. estimates a value for **every** country and year, including years and countries without surveys;
3. lets each country borrow information from other countries through a geographical hierarchy (country → region → super-region → world). The fewer data a country has, the more its estimate is pulled towards its region, and the wider its uncertainty;
4. models time trends as a linear component plus a **smooth non-linear component** (second-order random walk), so yearly series are smooth by construction (DD §7);
5. produces, for each estimate, a full probability distribution (the "posterior"), summarised by a central value (the posterior mean, confirmed by NCD-RisC on 22 Dec 2026) and a 95% credible interval.

### 2.2 Plain-language explanation for users [APPROVED 18 Dec 2026 — text proposed by the project owner]

Reference text for About the Data and download metadata:

> **Where do DIA's figures come from?**
>
> The figures presented in Diabetes Insights Africa (DIA) are estimates produced by statistical models, not direct counts of people living with diabetes.
>
> The estimates come from research conducted by the NCD Risk Factor Collaboration (NCD-RisC), which brought together 1,108 population-based studies involving approximately 141 million participants worldwide.
>
> Using these data and statistical modelling methods, researchers estimated diabetes prevalence and the proportion of people with diabetes who were treated, across countries and years, including places and periods where survey data were limited or unavailable.
>
> Because the amount and availability of data vary between countries, the level of uncertainty surrounding estimates also varies. Each estimate is therefore accompanied by a 95% uncertainty interval, which represents the range of values supported by the model's uncertainty assessment.
>
> These estimates are useful for exploring patterns and comparing countries, but they should not be interpreted as exact measurements or as diagnoses of individuals.
>
> **Source:** NCD Risk Factor Collaboration (NCD-RisC). Worldwide trends in diabetes prevalence and treatment from 1990 to 2022: a pooled analysis of 1108 population-representative studies with 141 million participants. *The Lancet*, 2024;404(10467):2077–2093.

Editorial adjustments to the owner's draft, for factual precision: "more than 1,000" → "1,108"; "other indicators" → "the proportion of people with diabetes who were treated" (the only other indicator available); full publication title inserted.

This text (or a shorter version) is the reference wording for About the Data and for download metadata; its translations are handled in I18N_GUIDELINES.md.

### 2.3 Consequences DIA must respect

| # | Consequence of the modelled nature | DIA rule |
|---|---|---|
| M-1 | Values exist for every country-year, even without data | Never imply that a value comes from a survey in that year |
| M-2 | Data-poor countries resemble their neighbours **partly by construction** | Geographical patterns must be described with caution, especially where several neighbouring countries have no data (see §12.3) |
| M-3 | Yearly series are smoothed | No interpretation of small annual changes or apparent turning points (§10) |
| M-4 | Uncertainty differs greatly between countries | Intervals always visible (FR-GEN-06) |
| M-5 | Estimates are outputs of one model, not independent samples | Classical significance tests between countries or years are not appropriate (§7.4) |

---

## 3. Data acquisition and preparation principles

All principles below are **[APPROVED]** in Documents 1 and 2; they are restated here as the methodological contract of the pipeline.

| # | Principle | Reference |
|---|---|---|
| A-P1 | The three raw files are used exactly as downloaded on 18 Dec 2026, identified by their SHA-256 fingerprints | DD §1.3 |
| A-P2 | Raw files are never modified, moved or extracted; the age-specific CSV is read from the ZIP in memory | FR-DATA-01, DD §2 |
| A-P3 | All processing is done by versioned, re-runnable code writing to `data/processed/` | FR-DATA-02 |
| A-P4 | The pipeline produces two tables (`country_estimates`, `age_specific_estimates`) and uses one reference table (`countries_africa`) | DD §14.2, §6.3 |
| A-P5 | Stored values remain proportions (0–1), unrounded; conversion to percentages happens only at display or export | DD §5 |
| A-P6 | The dashboard reads processed data only and recomputes nothing except the descriptive summaries defined in this document | FR-DATA-04 |

---

## 4. Data cleaning rules

### 4.1 What "cleaning" means for DIA

The inspection found **no errors to correct** (DD §12.1). "Cleaning" in DIA is therefore limited to **restructuring without changing any estimate**:

| # | Operation | Changes values? |
|---|---|---|
| C-1 | Filter to the 54 ISO3 codes | No |
| C-2 | Rename columns to short consistent names | No |
| C-3 | Split `Age` into `estimate_type` and `age_group` | No |
| C-4 | Normalise `Sex` to `women` / `men` | No (label only) |
| C-5 | Set the explicit order of age groups | No |
| C-6 | Attach M49 sub-region from the reference table | No (adds a column) |

Any operation that would change an estimate value (rounding, correcting, capping, smoothing, interpolating, imputing) is **forbidden** in the pipeline.

### 4.2 Mandatory validation checks [RECOMMENDATION — expected values from DD]

The pipeline must stop with an explicit error if any check fails.

| # | Check | Expected result |
|---|---|---|
| V-1 | SHA-256 of each raw file | Equals the values recorded in DD §1.3 |
| V-2 | Columns of each raw file | Exactly the 11 names listed in DD §3 |
| V-3 | Distinct ISO3 codes after filtering | 54, equal to the reference table |
| V-4 | Years | 1990–2022, 33 distinct values |
| V-5 | Sexes | `women`, `men` only |
| V-6 | Row count `country_estimates` | 7,128 |
| V-7 | Row count `age_specific_estimates` | 53,460 |
| V-8 | Duplicate keys | 0 |
| V-9 | Value range | All non-missing values in [0, 1] |
| V-10 | Interval order | lower ≤ estimate ≤ upper for every non-missing triple |
| V-11 | Missing values | Only treatment columns, only age groups 18-19, 20-24, 25-29 |
| V-12 | Equality with raw | Every processed value equals the corresponding raw value (FR-DATA-05) |

---

## 5. Missing-data handling

| Rule | Status |
|---|---|
| The only missing values are **structural** (treatment not estimated below age 30) — "not applicable", not "unknown" | [ESTABLISHED] by inspection, DD §11 |
| No imputation, interpolation, carrying forward or replacement by zero, ever | [APPROVED] FR-GEN-07, FR-DL-05 |
| "Not applicable" values are excluded from treatment charts by age, with an explanatory note ("Treatment is estimated from age 30") | [APPROVED] |
| Summaries (§9) are computed only over available values and always report the number of countries used (n) | [APPROVED] |
| If a future data version contained true gaps, they would be shown as "No estimate available" and counted as missing in n | [APPROVED] FR-GEN-07 |

---

## 6. Indicator selection

### 6.1 Indicators used in V1.0

| Priority | Indicator | Estimate type | Why it is selected |
|---|---|---|---|
| **Primary** | Prevalence of diabetes, adults 18+ | **Age-standardised** | The most comparable measure across countries and over time; answers RQ-1, RQ-2, RQ-3, RQ-5 |
| Secondary | Prevalence of diabetes, adults 18+ | Crude | Describes the actual situation in a population; answers RQ-6 |
| Secondary | Proportion of people with diabetes who were treated, 30+ | Age-standardised (default) and crude | The only health-system-related indicator available; answers RQ-7 |
| Secondary | Prevalence of diabetes by age group | Age-specific | Answers RQ-4 |
| Secondary | Proportion treated by age group (30+) | Age-specific | Completes RQ-4 for treatment |

[APPROVED] in FR-IND-01 to FR-IND-05; the primary/secondary hierarchy is a **[APPROVED]** that guides what appears by default in each section.

### 6.2 Why age-standardised is the default [APPROVED, FR-IND-03]

Diabetes is more frequent at older ages. Countries differ in age structure, and age structures change over time (populations age). A crude comparison would mix two effects: differences in diabetes **risk at a given age** and differences in **how old the population is**. Age-standardisation removes the second effect by applying the same (WHO standard) age weights to every country and year (DD §10). It is therefore the appropriate default whenever the question is "**higher or lower than**".

### 6.3 When crude estimates are the right choice [APPROVED]

| Question | Appropriate type |
|---|---|
| "Is prevalence higher in country A than in country B?" | Age-standardised |
| "Has prevalence increased in country A since 1990, beyond population ageing?" | Age-standardised |
| "What share of adults in country A actually live with diabetes?" | Crude |
| "How much did population ageing contribute?" | Comparison of crude and age-standardised (descriptive only, §12.1) |

### 6.4 Indicators explicitly not produced

No diagnosis rate, glycaemic control, incidence, mortality, number of people with diabetes, or combined women + men value (FR-IND-06, FR-GEN-10, DD §15).

---

## 7. Descriptive statistical methods

### 7.1 Allowed statistics

| # | Statistic | Definition | Unit | Status |
|---|---|---|---|---|
| S-1 | Point estimate with 95% credible interval | As published | % | [APPROVED] |
| S-2 | Absolute difference | Value B − value A (two years, two sexes, or two countries, **same indicator and estimate type**) | **percentage points (pp)** | [APPROVED] DD §5 |
| S-3 | Distribution of country estimates | n, median, minimum, maximum (with country names) of the point estimates of a group of countries | % | [APPROVED] D-3 |
| S-4 | Count of countries meeting a descriptive condition | e.g. "number of countries whose point estimate was higher in 2022 than in 1990" | count, with n | [APPROVED] |
| S-5 | Rank | Position of a country when point estimates are ordered, for one indicator, sex, year and estimate type | rank among 54 | [APPROVED], with rules in §8.3 |

### 7.2 Relative change (%)

A relative change ("+40%") can be misleading when the starting value is small, and it is easily confused with a difference in percentage points.

> **[APPROVED]** Do not display relative changes in V1.0. Use absolute differences in percentage points only.

### 7.1b Numerical conventions (v1.1)

Rounding and comparison rules are defined in ACCEPTANCE_CRITERIA.md §2.3 (NC-1 to NC-7, decision AC-D2, approved 21 Dec 2026): displayed percentages rounded to 1 decimal, half away from zero; differences computed from unrounded values, then rounded; "higher" uses strict comparison on unrounded values; medians use the standard definition.

### 7.3 Operations that are not allowed

| Forbidden operation | Why |
|---|---|
| Mean of country prevalences presented as a regional or African prevalence | Gives Cabo Verde the same weight as Nigeria; is not a population quantity (D-3) |
| Average of women and men values | Ignores different population sizes; violates FR-GEN-10 |
| Summing, averaging or subtracting interval bounds to build a new interval | Intervals do not combine arithmetically; the correlations needed are not published |
| Computing an interval for a median, a difference or a change | Requires the model's posterior samples, which DIA does not have |
| Combining prevalence (18+) and treatment (30+) in one calculation (e.g. "share of all adults treated") | Different age bases and denominators (DD §9.2) |
| Comparing crude and age-standardised values as if they were the same measure | Different weighting (DD §10) |
| Extrapolating beyond 2022 | Forecasting is out of scope |

### 7.4 Why no significance tests (t-tests, p-values, ANOVA)

Classical tests assume independent random samples. NCD-RisC estimates are **outputs of a single model** in which countries share information, with uncertainty already expressed by credible intervals. Applying a t-test to 54 country estimates would treat model outputs as observations and produce misleading "significance".

> **[APPROVED]** DIA reports no p-values and uses no statistical tests in V1.0. Statements about differences follow the wording patterns of §7.5.

### 7.5 Describing differences with the published intervals [APPROVED 18 Dec 2026, with the owner's precision]

DIA only has each estimate's own 95% interval, not the uncertainty of a **difference** between two estimates. DIA therefore **describes the intervals factually** and does not draw a statistical conclusion from them.

| Case | Approved wording pattern |
|---|---|
| Intervals overlap | "The estimate for A (X%) is higher than the estimate for B (Y%), but their uncertainty intervals overlap." |
| Intervals do not overlap | "The estimate for A (X%) is higher than the estimate for B (Y%), and their uncertainty intervals do not overlap." |

Rules:

0. Overlap is tested on unrounded values with closed intervals: **touching intervals count as overlapping** (ACCEPTANCE_CRITERIA.md NC-4, approved 21 Dec 2026, v1.1). This is the conservative choice.
1. Overlapping intervals do **not** show that two values are identical. DIA never says "no difference" or "the same level".
2. Non-overlapping intervals are **not** a substitute for a statistical test. DIA does not say "significant", "statistically significant", "clearly different" or "proven".
3. The same patterns apply to differences between years (trends), between women and men, and between countries.

---

## 8. Country-level analysis

### 8.1 Country profile content

For a selected country, for **women and men separately** (FR-EXP-03):

| Element | Indicator / type | Statistic |
|---|---|---|
| Latest level | Prevalence 18+, age-standardised, 2022 | S-1 |
| Change since 1990 | Same | S-2 in pp, with interval rule §7.5 |
| Trend | Same, 1990–2022 | Series with interval band |
| Crude vs age-standardised | Prevalence 18+, 2022 | Both S-1 values, explained (§12.1) |
| Treatment | Treated 30+, age-standardised, 2022 and 1990 | S-1, S-2 |
| Context | Sub-region median and range | S-3 |
| Data-availability flag | "No national survey data in the NCD-RisC analysis" when applicable | From PV-7 (DD §6.2) |

### 8.2 Data-availability flag [APPROVED]

For the countries confirmed in PV-7 as having **no input data** (provisional list: Burundi, Chad, Côte d'Ivoire, Equatorial Guinea, Gabon, Guinea-Bissau, Madagascar, Sierra Leone, South Sudan; Djibouti uncertain), DIA displays a visible note in the country profile, map tooltip and downloads:

> *"No survey data from this country were available to NCD-RisC. Its estimates are based mainly on data from other countries in the region and are more uncertain."*

The flag is displayed only after PV-7 is confirmed against Appendix Table 1 [PENDING VERIFICATION].

### 8.3 Rankings [RECOMMENDATION, building on FR-EXP-07]

| Rule | Reason |
|---|---|
| A ranking is defined for one indicator, one sex, one year and one estimate type (default: age-standardised) | Avoids mixing measures |
| Ranks are always shown with each country's interval | A rank alone hides uncertainty |
| Neighbouring ranks with overlapping intervals must not be described as different ("highest", "second-highest") with certainty; the wording patterns of §7.5 apply | §7.5 |
| Preferred wording: "among the highest estimated prevalences in Africa" rather than "the highest" | Robust to uncertainty |
| Ties in point estimates are shown as equal ranks | No artificial ordering |

---

## 9. Regional aggregation and comparison

### 9.1 The approved method (D-3, option A) [APPROVED]

A sub-region is described by the **distribution of its countries' point estimates**, for one indicator, one sex, one year and one estimate type:

| Output | Definition |
|---|---|
| n | Number of countries with an estimate (normally all countries of the sub-region) |
| Median | Middle value of the n point estimates (for even n, the average of the two middle values) |
| Minimum, maximum | Lowest and highest point estimates, with country names |
| All countries | Every country's estimate and interval, visible in the chart |

### 9.2 Why the median and not the mean [APPROVED]

- The median is less influenced by one extreme country.
- A mean of country values is easily misread as a population average (forbidden, §7.3), whereas "median country" is naturally read as "a typical country".

### 9.3 Showing every country [APPROVED]

Sub-regions contain only 5 to 18 countries. With so few values, quartiles or box plots are unstable and hide information. DIA should **show every country** (e.g. one dot per country with its interval) and add the median as a reference line, rather than replacing the countries with a summary.

### 9.4 Mandatory interpretation rules [APPROVED — FR-EXP-06]

1. Comparing distributions between sub-regions is valid.
2. Comparing medians is valid only if the interface states that each country has equal weight ("median of country estimates").
3. A regional prevalence requires population denominators and is not computed in V1.0.
4. A sub-region must never be described as more affected because it contains more countries.
5. An average of national estimates is never presented as a population-weighted regional prevalence.
6. Women and men are always summarised separately.

### 9.5 Africa as a whole

The same method applies to the 54 states together: "median of the 54 country estimates" (with minimum and maximum). It must never be labelled "prevalence in Africa" [APPROVED].

### 9.6 No uncertainty for summaries

The median, minimum and maximum are computed from point estimates. DIA cannot compute their uncertainty (§7.3); the interface must say so in the method note rather than show an invented interval.

### 9.7 Why NCD-RisC's own regional files are not used [APPROVED]

NCD-RisC publishes regional estimates, but its regions differ from UN M49 (North Africa is grouped with other regions outside Africa) [PENDING VERIFICATION of the exact grouping: appendix Table 2]. Mixing them with M49 sub-regions would confuse users. They may be cited in About the Data as context only.

### 9.8 Population-weighted estimates (option B) [FUTURE — V1.1 candidate]

If approved for V1.1, a population-weighted estimate would require: (1) an approved population source (e.g. UN World Population Prospects) by country, sex, year and age; (2) weighting crude prevalence by adult (18+) population to obtain a regional crude prevalence; (3) a clear note that no valid uncertainty interval can be derived from published country intervals; (4) a separate METHODOLOGY revision before implementation.

---

## 10. Historical trend analysis

### 10.1 What trends show

A country's 1990–2022 series is a **smooth modelled trajectory** (§2.1). It reliably conveys the overall direction and approximate size of change, not year-by-year events.

### 10.2 Rules [APPROVED]

| # | Rule |
|---|---|
| T-1 | Trends are shown with their 95% interval band, for women and men separately |
| T-2 | Default comparison of change: 1990 vs 2022 (full period), in percentage points; users may choose two other years |
| T-3 | Change statements follow the interval rule §7.5 |
| T-4 | No interpretation of short-term variations, turning points or acceleration within the series |
| T-5 | No link between a trend and a policy, programme or event (no causal claim) |
| T-6 | No projection beyond 2022; 2022 is never described as "today" or "current" |
| T-7 | Trend comparisons between countries use age-standardised estimates |

### 10.3 Additional source information

NCD-RisC's appendix reports the **posterior probability that prevalence increased** between 1990 and 2022 for each country (Appendix Figures 3 and 4). These probabilities are not in the downloadable files. They may be cited in About the Data as the source's own assessment, but DIA does not reproduce them in V1.0 [APPROVED].

---

## 11. Demographic analysis

### 11.1 Women and men [APPROVED FR-GEN-10, FR-TRD-02]

| Rule | Detail |
|---|---|
| Always separate | Two series, two values; never combined |
| Difference | Women − men in percentage points, same indicator, year and estimate type, with §7.5 |
| Wording | "Estimated prevalence was higher among women than among men in country X", never "women are at higher risk" (individual-level claim) |

### 11.2 Age groups

| Rule | Detail | Status |
|---|---|---|
| Source | AGE file, 15 groups (DD §8.2) | [APPROVED] |
| Nature | Age-specific values are neither crude nor standardised; they describe one age group directly, so they are comparable between countries for the same group | [ESTABLISHED] |
| Display order | Explicit order 18-19 … 85+ | [APPROVED] DD §8.2 |
| Unequal widths | The 18-19 group (2 years) and 85+ (open) must not be presented as equivalent to 5-year groups where this matters (e.g. in an x-axis with uniform spacing, add a note) | [APPROVED] |
| Treatment | Shown from 30-34 onwards only | [APPROVED] DD §11 |
| Wording | "Estimated prevalence was higher in older age groups", not "diabetes is caused by ageing" | [APPROVED] |

---

## 12. Comparability considerations

### 12.1 Crude vs age-standardised [APPROVED]

When both are displayed for one country, and because prevalence generally rises with age:

- If crude < age-standardised, the population is **younger** than the WHO standard population, so fewer people are in the high-prevalence older age groups.
- If crude > age-standardised, the population is **older** than the standard.

DIA may say this descriptively. It must not quantify "the effect of ageing" beyond this comparison.

### 12.2 Comparability across countries and years

| Comparison | Comparable? | Condition |
|---|---|---|
| Country vs country, same year | Yes | Same indicator, sex, estimate type (age-standardised by default) |
| Year vs year, same country | Yes | Same estimate type; age-standardised to remove ageing |
| Prevalence vs treatment | No arithmetic combination | Different denominators and age bases |
| DIA (NCD-RisC) vs other sources (IDF Diabetes Atlas, GBD, national surveys) | **No** | Different definitions, age ranges, methods and years |

### 12.3 Geographical patterns and model borrowing

Because data-poor countries are pulled towards their regional average (§2.1), **apparent regional homogeneity may partly be produced by the model**, especially where several neighbouring countries have no data (e.g. Central Africa: Chad, Gabon, Equatorial Guinea — provisional, PV-7). Map commentary must say "estimated" and avoid strong statements about regional clusters [APPROVED].

### 12.4 Differences from other published figures [APPROVED]

Users may know figures from the IDF Diabetes Atlas or national surveys, which often differ from NCD-RisC (e.g. IDF reports adults aged 20–79 and uses different methods). About the Data should include a short note explaining why figures differ, without judging which source is "right".

---

## 13. Uncertainty and limitations

### 13.1 How uncertainty is communicated

| Where | How | Status |
|---|---|---|
| Every single estimate | 95% interval shown or one interaction away | [APPROVED] FR-GEN-06 |
| Charts of series | Shaded interval band | [APPROVED] — details in UX_UI_GUIDELINES.md |
| Comparisons | Wording patterns of §7.5 | [APPROVED] |
| Summaries (median etc.) | Explicit note "no uncertainty interval can be computed for this summary" | [APPROVED] |
| Countries without data | Data-availability flag §8.2 | [APPROVED], after PV-7 |

### 13.2 Limitations

The full list is DATA_DICTIONARY.md §15 (L-1 to L-12). Methodological limitations added by DIA's own choices:

| # | Limitation |
|---|---|
| ML-1 | No regional or continental prevalence in V1.0 (only distributions of country estimates) |
| ML-2 | No uncertainty for differences, changes or summaries |
| ML-3 | Difference statements only describe whether intervals overlap; they do not conclude whether a difference is statistically credible |
| ML-4 | No statistical testing; no explanatory analysis |

---

## 14. Scientific integrity principles

### 14.1 Language guide [APPROVED]

| Avoid | Use instead |
|---|---|
| "X% of Nigerians have diabetes" | "Estimated age-standardised prevalence among women aged 18+ in Nigeria in 2022 was X%" |
| "Diabetes doubled in country A" (with overlapping intervals or relative wording) | "Estimated prevalence rose from X% to Y% (+Z percentage points)" |
| "Country A has the worst diabetes situation" | "Country A had among the highest estimated prevalences" |
| "Women are more at risk" | "Estimated prevalence was higher among women than men" |
| "Because of urbanisation / diet / poverty…" | No causal explanation; at most "Possible factors are discussed in the scientific literature" with a reference, in About the Data only |
| "Treatment coverage is 30%" | "An estimated 30% of people aged 30+ with diabetes were taking diabetes medication" |
| "Current prevalence" / "today" | "In 2022 (latest available year)" |
| "African prevalence" / "regional prevalence" | "Median of country estimates" |
| "No difference" / "statistically significant difference" | "The estimates differ, and their uncertainty intervals overlap" / "…do not overlap" (§7.5) |

### 14.2 Integrity checklist (applies to every chart, text and download)

1. Is the indicator, sex, age range, estimate type, year and source stated?
2. Is the uncertainty visible?
3. Is the wording descriptive, not causal or individual?
4. Is any summary correctly labelled (median of countries, not prevalence)?
5. Are women and men separate?
6. Are crude and age-standardised kept apart and labelled?

---

## 15. Source attribution and reproducibility

### 15.1 Attribution [APPROVED — NFR-13]

Short citation (charts, PNG exports, footers):

> *Source: NCD Risk Factor Collaboration (NCD-RisC), Lancet 2024. Processed by Diabetes Insights Africa.*

Full citation (About the Data, README, download metadata): as in DATA_DICTIONARY.md §17.

Statement required by NCD-RisC (About the Data, Download Center, README, download metadata), word for word and always in English, with the notice "Academic, non-commercial use only" next to it:

> The estimates presented here are sourced from the NCD Risk Factor Collaboration (NCD-RisC) and are publicly available at ncdrisc.org. The data should be interpreted in accordance with the methods and limitations described in the relevant NCD-RisC publication(s).

The phrase "Processed by DIA" makes clear that the selection and presentation, not the estimates, are DIA's.

### 15.2 Reproducibility chain [APPROVED]

| Link | Mechanism |
|---|---|
| Inputs | Three raw files, SHA-256 recorded (DD §1.3), download URLs |
| Environment | `requirements.txt` with pinned versions of the main packages |
| Processing | Re-runnable pipeline with validation checks V-1 to V-12 |
| Outputs | Processed tables plus a metadata record (source files, fingerprints, pipeline version, date) |
| Exploration | Notebooks that read processed data only, and are re-runnable from top to bottom |
| Decisions | This document and its change log |

### 15.3 Methodology change log

Any change to a rule of this document after validation must be recorded with its date, reason and affected documents, and approved by the project owner.

| Date | Version | Change |
|---|---|---|
| 2026-12-18 | 0.1 | First draft |
| 2026-12-18 | 0.2 | Owner's plain-language text (§2.2); §7.5 reworded to factual interval description; recommendations R-1 to R-9 approved |
| 2026-12-21 | 1.1 | §7.1b and §7.5 rule 0 added: rounding and comparison conventions (ACCEPTANCE_CRITERIA.md NC-1…NC-7, AC-D2). No other rule changed |
| 2026-12-22 | 1.2 | Central values are posterior means; required attribution and non-commercial use (answers from NCD-RisC) |
| 2026-12-22 | 1.3 | Map class thresholds: 0–30% by 5 points for prevalence, 0–60% by 10 points for treatment, with their rationale in UX_UI_GUIDELINES.md §14.2. No rule changed |

---

## 16. Summary of statuses

| Item | Status |
|---|---|
| Modelled nature, credible intervals, smoothing, borrowing | [ESTABLISHED — NCD-RisC] |
| Age-standardised by default; women/men separate; no combined values | [APPROVED] |
| Sub-regions = distribution of country estimates (option A) | [APPROVED] |
| Percentage points for differences; proportions stored | [APPROVED] |
| Validation checks V-1 to V-12 | [APPROVED] |
| No relative change in V1.0 (§7.2) | [APPROVED] |
| No significance tests (§7.4) | [APPROVED] |
| Interval wording patterns, factual description only (§7.5) | [APPROVED] with owner's precision |
| Ranking rules (§8.3) | [APPROVED] |
| Median, not mean; show every country (§9.2–9.3) | [APPROVED] |
| Data-availability flag (§8.2) | [APPROVED]; list [PENDING VERIFICATION] |
| Trend rules T-1 to T-7 | [APPROVED] |
| Language guide (§14.1) | [APPROVED] |
| Note on differences with other sources (§12.4) | [APPROVED] |
| Plain-language explanation (§2.2) | [APPROVED] (owner's text) |
| Population-weighted estimates | [FUTURE] V1.1 candidate |

---

## 17. References

- NCD Risk Factor Collaboration (NCD-RisC). Worldwide trends in diabetes prevalence and treatment from 1990 to 2022. *The Lancet*. 2024;404(10467):2077–2093. https://doi.org/10.1016/S0140-6736(24)02317-1 — main text and appendix: https://pmc.ncbi.nlm.nih.gov/articles/PMC7616842
- Ahmad OB et al. *Age standardization of rates: a new WHO standard*. GPE Discussion Paper No. 31. World Health Organization, 2001.
- DATA_DICTIONARY.md v1.0 and PROJECT_REQUIREMENTS.md v1.0 (DIA).

---

*End of METHODOLOGY.md v1.3 — v1.0 validated 18 Dec 2026; v1.1 minor update from ACCEPTANCE_CRITERIA.md; v1.2 posterior means and required attribution, v1.3 map class thresholds, 22 Dec 2026.*

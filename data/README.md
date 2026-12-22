# Data: source, attribution and terms of use

## Attribution

> The estimates presented here are sourced from the NCD Risk Factor Collaboration (NCD-RisC) and are publicly available at ncdrisc.org. The data should be interpreted in accordance with the methods and limitations described in the relevant NCD-RisC publication(s).

Publication: NCD Risk Factor Collaboration (NCD-RisC). Worldwide trends in diabetes prevalence and treatment from 1990 to 2022: a pooled analysis of 1108 population-representative studies with 141 million participants. *The Lancet*. 2024;404(10467):2077–2093. https://doi.org/10.1016/S0140-6736(24)02317-1

## Terms of use: academic, non-commercial use only

NCD-RisC allows the use of these data in Diabetes Insights Africa (DIA) for **academic, non-commercial purposes only**, with the attribution above. If you reuse the files in `processed/`, keep the attribution and respect the same limit. For any other use, contact NCD-RisC (https://ncdrisc.org).

These terms apply to the data. They are separate from any licence that may be given to DIA's code.

## Files

| File | Content |
|---|---|
| `processed/country_estimates.csv` | Age-standardised and crude estimates: 54 African countries, women and men, 1990–2022 (7,128 rows) |
| `processed/age_specific_estimates.csv` | The same for 15 age groups (53,460 rows) |
| `processed/build_manifest.json` | How the two tables were built: source files and their SHA-256, versions, result of the 12 checks |
| `reference/countries_africa.csv` | Country names (UN M49, in English, French and Arabic) and UN M49 sub-regions. Written by DIA, not NCD-RisC data |

The original NCD-RisC files are not published here. Download them from https://ncdrisc.org/data-downloads-diabetes.html.

## What DIA changed

DIA selected the 54 African countries, renamed the columns, joined the age-standardised and crude files, and added the UN M49 sub-region. **No estimate was changed, rounded, filled or combined.**

## How to read the values

- These are **modelled estimates for populations**, not individual measurements or diagnoses.
- Values are proportions from 0 to 1 (0.12 means 12%). Central values are posterior means; `_lower` and `_upper` are the bounds of the 95% credible interval.
- `prevalence` covers adults aged 18+; `treated` is the share of people **with diabetes** aged 30+ who take diabetes medication. Treatment cells are empty below age 30 because no estimate is published.
- For South Sudan, estimates before its formation apply to an equivalent territory.

The full description is in `docs/data_dictionary.md`.

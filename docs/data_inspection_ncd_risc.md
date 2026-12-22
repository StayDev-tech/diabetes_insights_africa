# Data Inspection Report: NCD-RisC Diabetes Files

**Project:** Diabetes Insights Africa
**Date of inspection:** 2026-12-18
**Scope:** read-only inspection of the three raw files in `data/raw/`. No file was modified, extracted or transformed.

## Summary

The three files are clean and consistent with one another:

- no empty cells and no duplicate rows;
- no row where a 95% uncertainty bound falls on the wrong side of its estimate;
- all 54 African countries in the project scope are present in every file.

The only missing values are the text code `"NA"` in the treatment columns of the age-specific file, for ages 18–29.

Points to handle before analysis:

1. Read the age-specific file with `"NA"` recognised as missing (the pandas default does this).
2. Indicator column names differ between the age-specific file and the other two, so standardise them before combining.
3. The meaning of the `Age` column changes from file to file ("Age-standardised", "Crude", or an age group).
4. Values are proportions between 0 and 1. Multiply by 100 for display as percentages.
5. Join tables on `ISO`, not on country names, which use non-standard spellings.

## Files inspected

| Short name | File | Size |
|---|---|---|
| Std | `NCD_RisC_Lancet_2024_Diabetes_age_standardised_countries.csv` | 2.1 MB |
| Crude | `NCD_RisC_Lancet_2024_Diabetes_crude_countries.csv` | 1.96 MB |
| Age-spec. | `NCD_RisC_Lancet_2024_Diabetes_age_specific_countries.zip` | 8.8 MB |

The ZIP holds a single file, `NCD_RisC_Lancet_2024_Diabetes_age_specific_countries.csv` (27.6 MB). It was read in memory and not extracted.

## Method

- **Encoding:** checked for a byte-order mark (BOM), then decoded each file strictly as UTF-8.
- **Separator:** detected with Python's `csv.Sniffer`.
- **Missing-value codes:** each file was first read with `dtype=str, keep_default_na=False`, so no value was converted automatically. On those raw strings, the inspection counted:
  - empty and whitespace-only cells;
  - cells with leading or trailing spaces;
  - 26 common placeholders: `NA`, `N/A`, `NaN`, `null`, `None`, `-`, `--`, `.`, `..`, `?`, `#N/A`, `inf` and variants.
- **Numeric conversion:** done only after that count. Known codes were mapped to missing, and any other non-numeric string would have raised an error.
- **Interval checks:** in each file, every estimate was paired with its bounds by matching column names (the suffixes ` lower 95% uncertainty interval` and ` upper 95% uncertainty interval`). The pairing was unambiguous in all three files.

## 1. File format

| | Std | Crude | Age-spec. |
|---|---|---|---|
| Encoding | UTF-8, no BOM, ASCII only | same | same |
| Separator / quote character | `,` / `"` | same | same |
| Line endings | CRLF | CRLF | CRLF |
| Shape (rows × columns) | 13,200 × 11 | 13,200 × 11 | 198,000 × 11 |

### Column names

**Std and Crude:** identical column names.

```
'Country/Region/World', 'ISO', 'Sex', 'Year', 'Age',
'Prevalence of diabetes (18+ years)',
'Prevalence of diabetes (18+ years) lower 95% uncertainty interval',
'Prevalence of diabetes (18+ years) upper 95% uncertainty interval',
'Proportion of people with diabetes who were treated (30+ years)',
'Proportion of people with diabetes who were treated (30+ years) lower 95% uncertainty interval',
'Proportion of people with diabetes who were treated (30+ years) upper 95% uncertainty interval'
```

**Age-spec.:** the first five columns are the same. The six indicator columns have no `(18+ years)` or `(30+ years)` suffix.

```
'Country/Region/World', 'ISO', 'Sex', 'Year', 'Age',
'Prevalence of diabetes',
'Prevalence of diabetes lower 95% uncertainty interval',
'Prevalence of diabetes upper 95% uncertainty interval',
'Proportion of people with diabetes who were treated',
'Proportion of people with diabetes who were treated lower 95% uncertainty interval',
'Proportion of people with diabetes who were treated upper 95% uncertainty interval'
```

### Data types (pandas default read)

| Column | Type |
|---|---|
| `Country/Region/World`, `ISO`, `Sex`, `Age` | str |
| `Year` | int64 |
| The six indicator columns | float64 |

### First row of each file (values rounded)

| File | Country | ISO | Sex | Year | Age | Prevalence | Lower | Upper | Treated | Lower | Upper |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Std | Afghanistan | AFG | Men | 1990 | Age-standardised | 0.1022 | 0.0432 | 0.1853 | 0.2348 | 0.0848 | 0.4646 |
| Crude | Afghanistan | AFG | Men | 1990 | Crude | 0.0766 | 0.0308 | 0.1460 | 0.2269 | 0.0801 | 0.4536 |
| Age-spec. | Afghanistan | AFG | Men | 1990 | 18-19 | 0.0123 | 0.0009 | 0.0479 | NA | NA | NA |

In every file, the next four rows are Afghanistan, Men, for the years 1991 to 1994.

## 2. Categories and identifiers

| | Std | Crude | Age-spec. |
|---|---|---|---|
| `Sex` | Men 6,600 / Women 6,600 | Men 6,600 / Women 6,600 | Men 99,000 / Women 99,000 |
| `Age` | `Age-standardised`: 13,200 | `Crude`: 13,200 | 15 age groups, 13,200 rows each (see section 8) |
| `Year` | 1990–2022, 33 years | same | same |
| Unique country names / ISO codes | 200 / 200 | 200 / 200 | 200 / 200 |
| ISO codes that are not 3 capital letters | none | none | none |
| Each ISO code maps to exactly one country name | yes | yes | yes |

The panel is complete: 200 countries × 2 sexes × 33 years = 13,200 rows, which is the row count of Std and Crude.

## 3. Missing values and numeric ranges

| | Empty cells | Text codes found | Other non-numeric strings in numeric columns |
|---|---|---|---|
| Std | 0 | none | none |
| Crude | 0 | none | none |
| Age-spec. | 0 | `"NA"`: 39,600 in each of the three treatment columns | none |

**Where the `"NA"` values are:** they cover exactly the age groups 18-19, 20-24 and 25-29 (3 × 13,200 rows). The same rows are missing in all three treatment columns. This matches the "(30+ years)" scope of the treatment indicator in the other two files. The prevalence columns have no missing values.

**All values are proportions between 0 and 1, not percentages.**

| Column | Std (min–max) | Crude (min–max) | Age-spec. (min–max) |
|---|---|---|---|
| Prevalence | 0.0179–0.3691 | 0.0238–0.3630 | 0.0012–0.7834 |
| Prevalence, lower bound | 0.0086–0.2963 | 0.0074–0.2891 | 0.0001–0.6045 |
| Prevalence, upper bound | 0.0253–0.5401 | 0.0375–0.5501 | 0.0044–0.9485 |
| Treated | 0.0557–0.8604 | 0.0430–0.8796 | 0.0089–0.9190 |
| Treated, lower bound | 0.0154–0.7415 | 0.0137–0.7638 | 0.0000024–0.7863 |
| Treated, upper bound | 0.1163–0.9456 | 0.0902–0.9566 | 0.0337–0.9955 |

## 4. Uncertainty interval checks

| File / indicator | Complete rows | Lower > estimate | Estimate > upper | Lower > upper |
|---|---|---|---|---|
| Std, prevalence | 13,200 | 0 | 0 | 0 |
| Std, treated | 13,200 | 0 | 0 | 0 |
| Crude, prevalence | 13,200 | 0 | 0 | 0 |
| Crude, treated | 13,200 | 0 | 0 | 0 |
| Age-spec., prevalence | 198,000 | 0 | 0 | 0 |
| Age-spec., treated | 158,400 (rows with `NA` excluded) | 0 | 0 | 0 |

## 5. Duplicates

- On the key (`ISO`, `Sex`, `Year`, `Age`): 0 in all three files.
- Fully identical rows: 0 in all three files.

## 6. Regions or "World" rows

There are none. Even though the first column is called `Country/Region/World`, all 200 entries are countries or territories with a valid ISO3 code. No name refers to the world, a region, an income group or a continent. The only names that contain such keywords are actual countries: American Samoa, Central African Republic, South Africa and United States of America.

The list does include some non-sovereign territories, such as ASM, BMU, COK, GRL, NIU, PRI, PYF, TKL, TWN and PSE. None of them is in Africa.

## 7. Africa coverage

All 54 codes in the project scope are present in all three files, under the same name in each.

| Region | ISO code and name used in the files |
|---|---|
| Northern (6) | DZA Algeria · EGY Egypt · LBY Libya · MAR Morocco · SDN Sudan · TUN Tunisia |
| Western (16) | BEN Benin · BFA Burkina Faso · CPV Cabo Verde · CIV `Cote d'Ivoire` · GMB Gambia · GHA Ghana · GIN Guinea · GNB `Guinea Bissau` · LBR Liberia · MLI Mali · MRT Mauritania · NER Niger · NGA Nigeria · SEN Senegal · SLE Sierra Leone · TGO Togo |
| Middle (9) | AGO Angola · CMR Cameroon · CAF Central African Republic · TCD Chad · COG Congo · COD `DR Congo` · GNQ Equatorial Guinea · GAB Gabon · STP `Sao Tome and Principe` |
| Eastern (18) | BDI Burundi · COM Comoros · DJI Djibouti · ERI Eritrea · ETH Ethiopia · KEN Kenya · MDG Madagascar · MWI Malawi · MUS Mauritius · MOZ Mozambique · RWA Rwanda · SYC Seychelles · SOM Somalia · SSD South Sudan · UGA Uganda · TZA Tanzania · ZMB Zambia · ZWE Zimbabwe |
| Southern (5) | BWA Botswana · SWZ Eswatini · LSO Lesotho · NAM Namibia · ZAF South Africa |

Some names differ from common spellings:

- `Cote d'Ivoire` has no accent;
- `Guinea Bissau` has no hyphen;
- the files use `DR Congo`, `Sao Tome and Principe` and `Tanzania`.

Joins should therefore use ISO codes, not names.

**Other African codes:** ESH (Western Sahara), REU (Réunion), MYT (Mayotte), SHN (Saint Helena), IOT and ATF are absent. A manual review of the full list of 200 entities found no African entity beyond the 54 above.

## 8. Cross-file comparison and the age-specific format

**What the three files share:**

- the same 200 ISO codes, with the same country names;
- the same 33 years (1990–2022);
- the same two sexes (Men, Women);
- the same 13,200 (`ISO`, `Sex`, `Year`) combinations.

**Column names:** Std and Crude have identical column names. The age-specific file shares the first five columns, but its six indicator columns are named differently (no age suffix).

**Age-specific file format:** long format, with one row per country, sex, year and age group. The `Age` column holds 15 groups, and every (`ISO`, `Sex`, `Year`) combination has all 15 of them:

`18-19, 20-24, 25-29, 30-34, 35-39, 40-44, 45-49, 50-54, 55-59, 60-64, 65-69, 70-74, 75-79, 80-84, 85plus`

- **Labels:** they are text with a hyphen, and the last one is `85plus`, not `85+`. They do not sort correctly as text, so the order should be set explicitly.
- **Indicators:** diabetes prevalence, available for all age groups, and the proportion of people with diabetes who were treated, available from 30-34 upwards (`"NA"` for ages 18-29). Each comes with its lower and upper 95% bounds.

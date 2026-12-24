# Diabetes Insights Africa (DIA)

A Data Science exploration of diabetes trends across African populations, 1990–2022.

DIA is an interactive dashboard, in English and French, built with Python and Streamlit. It presents the estimates published by the NCD Risk Factor Collaboration (NCD-RisC) for the 54 African member states of the United Nations, always with their uncertainty.

**DIA shows modelled estimates for populations. It does not diagnose diabetes or assess the risk of any person, and it does not explain causes.**

![The map of DIA: estimated diabetes prevalence among women in 2022, by country](images/screenshots/map.png)

## What you can do

| Section | Content |
|---|---|
| Overview | What DIA is, and a few headline facts |
| Explore Africa | Map, country profiles, comparison of up to five countries, the five UN sub-regions |
| Trends & Demographics | Changes from 1990 to 2022, women and men side by side, 15 age groups |
| Download Center | The complete tables, their documentation, and how to cite them |
| About the Data | Source, definitions, methods, coverage, limits, accessibility and privacy |

Two indicators are available: the **prevalence** of diabetes (adults aged 18 and over) and the proportion of **people with diabetes** aged 30 and over who take **treatment**. Every chart can be downloaded as an image, and the data as a table with its source and explanations. Each country also has a three-page profile in PDF.

## Data source and terms of use

> The estimates presented here are sourced from the NCD Risk Factor Collaboration (NCD-RisC) and are publicly available at ncdrisc.org. The data should be interpreted in accordance with the methods and limitations described in the relevant NCD-RisC publication(s).

NCD Risk Factor Collaboration (NCD-RisC). Worldwide trends in diabetes prevalence and treatment from 1990 to 2022: a pooled analysis of 1108 population-representative studies with 141 million participants. *The Lancet*. 2024;404(10467):2077–2093. https://doi.org/10.1016/S0140-6736(24)02317-1

**Academic, non-commercial use only.** Details and file descriptions: [data/README.md](data/README.md).

## Install and start

You need [Python](https://www.python.org/downloads/) 3.11 or later (DIA is developed with 3.14.3), [Git](https://git-scm.com/downloads), and Google Chrome to download charts as images and country profiles as PDF. Without Chrome, DIA works but does not show these buttons.

In the Windows Command Prompt:

```bat
git clone https://github.com/StayDev-tech/diabetes_insights_africa.git
cd diabetes_insights_africa
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```

On macOS or Linux, write `.venv/bin/python` instead of `.venv\Scripts\python.exe`.

DIA opens at http://localhost:8501. Press Ctrl+C in the Command Prompt to stop it. The prepared data are in the repository, so nothing else is needed.

## Prepare the data again (optional)

This rebuilds the files of `data/processed/` from the original NCD-RisC files.

1. Open https://ncdrisc.org/data-downloads-diabetes.html and download the three files of country estimates:
   - `NCD_RisC_Lancet_2024_Diabetes_age_standardised_countries.csv`
   - `NCD_RisC_Lancet_2024_Diabetes_crude_countries.csv`
   - `NCD_RisC_Lancet_2024_Diabetes_age_specific_countries.zip`
2. Put them in `data/raw/` without opening, renaming or extracting them.
3. Run:

```bat
.venv\Scripts\python.exe -m pipeline.build_processed_data
```

The program first checks that the files are exactly those used by DIA (SHA-256 fingerprints, listed in [docs/raw_data_checksums.md](docs/raw_data_checksums.md)). It then selects the African countries, runs 12 quality checks, and compares every value with the original files. If a check fails, nothing is written.

## Tests

The tests also read the original files, so follow steps 1 and 2 above first.

```bat
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m pytest
.venv\Scripts\python.exe scripts\check_translations.py
```

## How the code is organised

| Folder | Role |
|---|---|
| `streamlit_app.py`, `app_pages/` | Entry point, and one file per section |
| `dia/methods/` | The calculations: medians, differences, overlap of intervals |
| `dia/charts/`, `dia/ui/`, `dia/exports/` | Charts, page elements, downloads |
| `dia/data/`, `dia/i18n/` | Loading of the tables, translations and number formats |
| `i18n/` | All the texts, in English and French |
| `pipeline/` | Preparation and quality checks of the data |
| `data/` | Processed tables and list of countries; `data/raw/` is never published |
| `docs/` | Requirements, methodology, design and acceptance criteria |
| `tests/` | Automated tests |

While you change the code, start DIA with `--server.fileWatcherType auto` to see changes without restarting it. This is off by default because it slows the pages down on Windows.

## Limits

- The figures are modelled estimates, more uncertain where few or no surveys exist. Many uncertainty intervals overlap, so an order between countries is often uncertain.
- The period ends in 2022. There are no figures for regions or cities, and type 1 and type 2 diabetes are counted together.
- Women and men are always shown separately. DIA calculates no value for both, and no prevalence for Africa or for a sub-region: a median of country estimates is not a regional prevalence.
- Arabic is prepared in the code but not available yet.

More in the "About the Data" section of DIA and in [docs/methodology.md](docs/methodology.md).

## Author and acknowledgements

Designed and developed by StayDev. DIA thanks NCD-RisC for making its estimates available. NCD-RisC did not take part in DIA and is not responsible for its content.

The Inter and Noto Sans Arabic fonts are distributed under the SIL Open Font License (see `static/fonts/`).

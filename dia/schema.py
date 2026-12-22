"""Structure of DIA's processed tables: one definition, shared by the pipeline and the app.

The pipeline uses it when writing and the app when reading, so the two can never disagree
silently (docs/technical_architecture.md, section 5.3).
"""

# --- Codes -----------------------------------------------------------------------------
SEXES = ("women", "men")  # never combined: NCD-RisC publishes no combined value
ESTIMATE_TYPES = ("age_standardised", "crude")
YEARS = tuple(range(1990, 2023))  # 1990 to 2022 inclusive, 33 years

# The order matters: charts and tables show age groups from youngest to oldest.
AGE_GROUPS = (
    "18-19", "20-24", "25-29", "30-34", "35-39", "40-44", "45-49", "50-54",
    "55-59", "60-64", "65-69", "70-74", "75-79", "80-84", "85plus",
)
# NCD-RisC publishes no treatment estimate below age 30, so these cells are truly empty.
AGE_GROUPS_WITHOUT_TREATMENT = ("18-19", "20-24", "25-29")

# M49 sub-region code: (DIA key, number of countries). UN classification, unmodified.
SUBREGIONS = {
    "015": ("northern_africa", 6),
    "011": ("western_africa", 16),
    "017": ("middle_africa", 9),
    "014": ("eastern_africa", 18),
    "018": ("southern_africa", 5),
}
N_COUNTRIES = 54

# --- Columns ---------------------------------------------------------------------------
PREVALENCE = ("prevalence", "prevalence_lower", "prevalence_upper")
TREATED = ("treated", "treated_lower", "treated_upper")
VALUES = PREVALENCE + TREATED  # all are proportions between 0 and 1, never percentages

COUNTRY_KEY = ("iso3", "sex", "year", "estimate_type")
AGE_KEY = ("iso3", "sex", "year", "age_group")
COUNTRY_COLUMNS = ("iso3", "m49_subregion_key", "sex", "year", "estimate_type") + VALUES
AGE_COLUMNS = ("iso3", "m49_subregion_key", "sex", "year", "age_group") + VALUES

REFERENCE_COLUMNS = (
    "iso3", "m49_subregion_code", "m49_subregion_key", "name_source",
    "name_en", "name_fr", "name_ar", "name_short_en", "name_short_fr", "name_short_ar",
)

# --- Expected sizes --------------------------------------------------------------------
N_COUNTRY_ROWS = N_COUNTRIES * len(SEXES) * len(YEARS) * len(ESTIMATE_TYPES)  # 7,128
N_AGE_ROWS = N_COUNTRIES * len(SEXES) * len(YEARS) * len(AGE_GROUPS)  # 53,460

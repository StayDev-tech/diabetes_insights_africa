"""DIA's constants. Kept in one place so that the app, the exports and the pipeline agree."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = ROOT / "data" / "processed"
REFERENCE_FILE = ROOT / "data" / "reference" / "countries_africa.csv"
TRANSLATIONS_DIR = ROOT / "i18n"
LOGO_FILE = ROOT / "images" / "branding" / "dia_logo.png"  # the owner's logo, never modified

# Arabic is prepared but only offered once it is complete and reviewed (V1.1).
RELEASED_LANGUAGES = ("en", "fr")

# Safety switch for every CSV download. On since NCD-RisC confirmed the right to redistribute.
CSV_DOWNLOADS_ENABLED = True

GITHUB_URL = "https://github.com/StayDev-tech/diabetes_insights_africa"
NCD_RISC_DOWNLOAD_URL = "https://ncdrisc.org/data-downloads-diabetes.html"

# Wording required by NCD-RisC (confirmed 22 Dec 2026). Never shorten, translate or reword it:
# a translation may be shown next to it, never in its place.
NCD_RISC_ATTRIBUTION = (
    "The estimates presented here are sourced from the NCD Risk Factor Collaboration (NCD-RisC) "
    "and are publicly available at ncdrisc.org. The data should be interpreted in accordance with "
    "the methods and limitations described in the relevant NCD-RisC publication(s)."
)
NCD_RISC_TERMS = "Academic, non-commercial use only."
NCD_RISC_CITATION = (  # always in its original English
    "NCD Risk Factor Collaboration (NCD-RisC). Worldwide trends in diabetes prevalence and treatment "
    "from 1990 to 2022: a pooled analysis of 1108 population-representative studies with 141 million "
    "participants. The Lancet. 2024;404(10467):2077–2093. https://doi.org/10.1016/S0140-6736(24)02317-1"
)

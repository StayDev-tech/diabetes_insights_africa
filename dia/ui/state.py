"""The visitor's selections, shared by every section (docs/technical_architecture.md, section 9.3).

Selections are codes (for example "CMR" or "women"), never translated names, so changing language
keeps them. They are also written in the page address, which makes a link shareable and lets them
survive the reload needed to change between light and dark.
"""
import streamlit as st

from dia import schema, settings

INDICATORS = ("prevalence", "treated")
DEFAULTS = {
    "indicator": "prevalence",
    "estimate_type": "age_standardised",
    "sex": "women",
    "year": 2022,
    "country": None,
}


def _valid(name, text, countries):
    """The value read from the address if it is allowed, else the default. Never trust an address."""
    if name == "year":
        return int(text) if text.isascii() and text.isdigit() and int(text) in schema.YEARS else DEFAULTS[name]
    allowed = {"indicator": INDICATORS, "estimate_type": schema.ESTIMATE_TYPES, "sex": schema.SEXES, "country": countries}
    return text if text in allowed[name] else DEFAULTS[name]


def first_language():
    """Address, then browser, then English. A language that is not released is never used."""
    if (asked := st.query_params.get("lang")) is not None:
        return asked if asked in settings.RELEASED_LANGUAGES else "en"
    browser = (st.context.locale or "").split("-")[0].lower()
    return browser if browser in settings.RELEASED_LANGUAGES else "en"


def start_language():
    if "lang" not in st.session_state:
        st.session_state.lang = first_language()


def start_selections(countries):
    for name, default in DEFAULTS.items():
        if name not in st.session_state:
            text = st.query_params.get(name)
            st.session_state[name] = default if text is None else _valid(name, text, countries)


def write_address():
    """Only selections that differ from the default, to keep the address short."""
    chosen = {n: str(st.session_state[n]) for n, d in DEFAULTS.items() if n in st.session_state and st.session_state[n] != d}
    wanted = {"lang": st.session_state.lang} | chosen
    if st.query_params.to_dict() != wanted:
        st.query_params.from_dict(wanted)

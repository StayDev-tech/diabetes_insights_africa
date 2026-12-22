"""The visitor's selections, shared by every section (docs/technical_architecture.md, section 9.3).

Selections are codes (for example "CMR" or "women"), never translated names, so changing language
keeps them. They are also written in the page address, which makes a link shareable and lets them
survive the reload needed to change between light and dark.
"""
import streamlit as st

from dia import schema, settings

INDICATORS = ("prevalence", "treated")
VIEWS = ("map", "profile", "compare", "subregions")  # inside Explore Africa
MAX_COMPARED = 5
TREND_VIEWS = ("time", "sexes", "ages")  # inside Trends & Demographics
SCOPES = ("africa", "subregion", "country", "countries")
DEFAULTS = {
    "indicator": "prevalence",
    "estimate_type": "age_standardised",
    "sex": "women",
    "year": 2022,
    "country": None,
    "compare": (),  # in the order chosen by the visitor
    "view": "map",
    "trend_view": "time",
    "scope": "africa",
    "period": (schema.YEARS[0], schema.YEARS[-1]),
}


def _valid(name, text, countries):
    """The value read from the address if it is allowed, else the default. Never trust an address."""
    if name == "year":
        return int(text) if text.isascii() and text.isdigit() and int(text) in schema.YEARS else DEFAULTS[name]
    if name == "compare":
        return tuple(dict.fromkeys(code for code in text.split(",") if code in countries))[:MAX_COMPARED]
    if name == "period":
        years = [int(part) for part in text.split(",") if part.isascii() and part.isdigit() and int(part) in schema.YEARS]
        return (years[0], years[1]) if len(years) == 2 and years[0] <= years[1] else DEFAULTS[name]
    allowed = {"view": VIEWS, "trend_view": TREND_VIEWS, "scope": SCOPES, "indicator": INDICATORS, "estimate_type": schema.ESTIMATE_TYPES, "sex": schema.SEXES, "country": countries}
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
            if name == "scope" and text is None and st.session_state.country:
                st.session_state.scope = "country"  # a link to a country opens its own trend


def _text(value):
    return ",".join(map(str, value)) if isinstance(value, tuple) else str(value)


def open_country(iso3):
    """Used by the map, the lists and the charts: choosing a country opens its profile."""
    st.session_state.country = iso3
    st.session_state.view = "profile"
    st.session_state.scope = "country"


def compare_country(iso3):
    """Add a country to the comparison (5 at most) and open it."""
    chosen = st.session_state.compare
    if iso3 not in chosen and len(chosen) < MAX_COMPARED:
        st.session_state.compare = (*chosen, iso3)
    st.session_state.view = "compare"


def reset(names):
    for name in names:
        st.session_state[name] = DEFAULTS[name]


def write_address():
    """Only selections that differ from the default, to keep the address short."""
    chosen = {n: _text(st.session_state[n]) for n, d in DEFAULTS.items() if n in st.session_state and st.session_state[n] != d}
    wanted = {"lang": st.session_state.lang} | chosen
    if st.query_params.to_dict() != wanted:
        st.query_params.from_dict(wanted)

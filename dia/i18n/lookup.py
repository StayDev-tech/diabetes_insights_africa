"""Find the text for a key in the active language (docs/i18n_guidelines.md, sections 3 to 5)."""
import functools
import json
import logging

import streamlit as st

from dia import settings

SOURCE_LANGUAGE = "en"
RIGHT_TO_LEFT = ("ar",)  # the only place where a direction is declared
log = logging.getLogger("dia.i18n")


@functools.cache
def texts(lang):
    return json.loads((settings.TRANSLATIONS_DIR / f"{lang}.json").read_text(encoding="utf-8"))


def language():
    return st.session_state.get("lang", SOURCE_LANGUAGE)


def direction(lang=None):
    return "rtl" if (lang or language()) in RIGHT_TO_LEFT else "ltr"


def t(key, lang=None, **values):
    """The translated text, with its named values inserted. Missing translation: English, and a log line."""
    lang = lang or language()
    template = texts(lang).get(key)
    if not template:
        log.warning("Missing translation: %s (%s)", key, lang)
        template = texts(SOURCE_LANGUAGE)[key]
    if direction(lang) == "rtl":  # keep numbers and Latin words in one block inside Arabic text
        values = {name: f"\u2068{value}\u2069" for name, value in values.items()}
    return template.format(**values)

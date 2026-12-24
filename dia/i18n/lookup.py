"""Find the text for a key in the active language (docs/i18n_guidelines.md, sections 3 to 5)."""
import contextlib
import contextvars
import functools
import json
import logging

import streamlit as st

from dia import settings

SOURCE_LANGUAGE = "en"
RIGHT_TO_LEFT = ("ar",)  # the only place where a direction is declared
log = logging.getLogger("dia.i18n")
_fixed = contextvars.ContextVar("language", default=None)


@functools.cache
def texts(lang):
    return json.loads((settings.TRANSLATIONS_DIR / f"{lang}.json").read_text(encoding="utf-8"))


def language():
    return _fixed.get() or st.session_state.get("lang", SOURCE_LANGUAGE)


@contextlib.contextmanager
def using(lang):
    """Fix the language while a page or a file is built.

    A file is built after a click, where the visitor's choices cannot be read. For a page, it is only faster.
    """
    token = _fixed.set(lang)
    try:
        yield
    finally:
        _fixed.reset(token)


@functools.cache
def content(name, lang):
    """A long text written in Markdown."""
    return (settings.TRANSLATIONS_DIR / "content" / lang / f"{name}.md").read_text(encoding="utf-8")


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

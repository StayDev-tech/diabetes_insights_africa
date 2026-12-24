"""Translations and number formats (AC-I18N-04, 05, 06, 08, 09, 11)."""
import ast
import json
import re

import pytest

from dia import settings
from dia.i18n import format as fmt
from dia.i18n import lookup
from scripts import check_translations


def test_translation_files_are_complete():
    assert check_translations.check() == []


@pytest.mark.parametrize(("texts", "expected"), [
    ({}, "missing key"), ({"a": "Le {n}", "b": "x"}, "extra key"), ({"a": " "}, "empty text"),
    ({"a": "Le {m}"}, "different placeholders"), ({"a": "<b>{n}</b>"}, "HTML"),
    ({"a": "{n} significatif"}, "forbidden wording")])
def test_the_translation_check_detects_problems(texts, expected):
    assert any(expected in p for p in check_translations.problems_in("fr", texts, {"a": "The {n}"}))


def test_glossary_terms_are_used_consistently():
    """AC-I18N-08: when the English text uses a term of i18n/glossary.csv, the French text uses its French form."""
    terms = {r"uncertainty interval": "intervalles? d'incertitude", r"\bmedian": "médiane", r"\bcrude\b": r"\bbrut", r"age-standardised": "standardisée?s? sur l'âge",
             r"\bsub-region": "sous-région", r"percentage points": "points de pourcentage", r"\bwomen\b": "femmes", r"(?<!wo)\bmen\b": "hommes",
             r"\bprevalence\b": "prévalence", r"\bage groups?\b": "groupes? d'âge", r"\bmodelled\b": "modélisée?s?|modèle"}
    english, french = (json.loads((settings.TRANSLATIONS_DIR / f"{lang}.json").read_text(encoding="utf-8")) for lang in ("en", "fr"))
    assert [(key, term) for key, text in english.items() for term, form in terms.items() if key != "overview.fact.change.value"  # only placeholders
            if re.search(term, text, re.IGNORECASE) and not re.search(form, french[key], re.IGNORECASE)] == []


def test_missing_translation_shows_english_and_is_logged(monkeypatch, caplog):
    english, french = lookup.texts("en"), dict(lookup.texts("fr"))
    del french["nav.about"]
    monkeypatch.setattr(lookup, "texts", {"en": english, "fr": french}.get)
    assert lookup.t("nav.about", "fr") == "About the Data"
    assert "nav.about" in caplog.text


@pytest.mark.parametrize(("lang", "percent", "interval", "up", "down"), [
    ("en", "12.4%", "12.4% (9.1–16.2)", "+2.1 percentage points", "−2.1 percentage points"),
    ("fr", "12,4\u202f%", "12,4\u202f% (9,1–16,2)", "+2,1 points de pourcentage", "−2,1 points de pourcentage")])
def test_formats_of_the_guidelines(lang, percent, interval, up, down):
    assert fmt.percent(0.124, lang) == percent
    assert fmt.with_interval(0.124, 0.091, 0.162, lang) == interval
    assert fmt.change(0.10, 0.121, lang) == up
    assert fmt.change(0.121, 0.10, lang) == down


def test_rounding_is_half_away_from_zero_on_the_decimal_value():
    assert fmt.percent(0.1235, "en") == "12.4%"
    assert fmt.percent(0.1225, "en") == "12.3%"  # Python's round() would give 12.2
    assert fmt.percent(0.0005, "en") == "0.1%"
    assert fmt.percent(1, "en") == "100.0%"
    assert fmt.change(0.1000, 0.1001, "en") == "0.0 percentage points"  # no sign on a displayed zero


def test_change_uses_unrounded_values():
    """10.04% to 12.06% is +2.0 points, although the displayed 10.0% and 12.1% suggest 2.1."""
    assert (fmt.percent(0.1004, "en"), fmt.percent(0.1206, "en")) == ("10.0%", "12.1%")
    assert fmt.change(0.1004, 0.1206, "en") == "+2.0 percentage points"


def test_years_counts_and_dates():
    assert fmt.period(1990, 2022) == "1990–2022"
    assert (fmt.count(7128, "en"), fmt.count(7128, "fr"), fmt.count(54, "fr")) == ("7,128", "7\u202f128", "54")
    assert fmt.full_date("2026-12-18", "en") == "18 December 2026"
    assert fmt.full_date("2026-12-18", "fr") == "18 décembre 2026"


def test_no_visible_text_is_written_in_the_code():
    """Every text given to a display function must come from t(), never from the code itself."""
    display = {"title", "header", "subheader", "write", "markdown", "caption", "text", "info", "warning", "error",
               "success", "button", "link_button", "note", "block", "selectbox", "segmented_control", "slider"}
    files = [settings.ROOT / "streamlit_app.py", *(settings.ROOT / "app_pages").glob("*.py"),
             *(settings.ROOT / "dia" / "ui").glob("*.py")]
    found = []
    for file in files:
        for node in ast.walk(ast.parse(file.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Call) and "getLogger" not in ast.unparse(node.func) and getattr(node.func, "attr", getattr(node.func, "id", "")) in display:
                for arg in [*node.args, *(k.value for k in node.keywords if k.arg in ("label", "help", "placeholder"))]:
                    if isinstance(arg, ast.Constant) and isinstance(arg.value, str) and not re.fullmatch(r"dia-[a-z]+", arg.value):
                        found.append(f"{file.name}:{node.lineno} {arg.value!r}")
    assert found == []

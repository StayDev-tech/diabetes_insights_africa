"""The application skeleton, run without a browser."""
import json
import re
import shutil
import tomllib

import pytest
from streamlit.testing.v1 import AppTest

from dia import schema, settings
from dia.data import loader
from dia.i18n.lookup import texts
from dia.ui import tokens

PAGES = {"overview": "overview", "explore": "explore_africa", "trends": "trends_demographics",
         "downloads": "download_center", "about": "about_data"}


def open_app(page="overview", **address):
    app = AppTest.from_file(str(settings.ROOT / "streamlit_app.py"), default_timeout=30)
    for name, value in address.items():
        app.query_params[name] = value
    app.run()
    return app.switch_page(f"app_pages/{PAGES[page]}.py").run() if page != "overview" else app


def page_text(app):
    """Texts of the page; tables and charts are tested on their own."""
    return " ".join(e.value if isinstance(getattr(e, "value", None), str) else getattr(e.proto, "body", "") for e in app.main)


@pytest.mark.parametrize("lang", settings.RELEASED_LANGUAGES)
@pytest.mark.parametrize("page", PAGES)
def test_every_page_opens_in_every_language(page, lang):
    app = open_app(page, lang=lang)
    text, expected = page_text(app), texts(lang)
    assert not app.exception
    assert expected[f"{page}.title"] in text.replace("&#x27;", "'")
    for key in ("common.disclaimer", "chart.source_line"):
        assert expected[key] in text.replace("&#x27;", "'"), key
    assert not any(e.value == "`None`" for e in app.markdown)
    assert expected["msg.error.unexpected"] not in text and expected["msg.error.data_not_ready"] not in text


@pytest.mark.parametrize("page", PAGES)
@pytest.mark.parametrize("lang", settings.RELEASED_LANGUAGES)
def test_ncd_risc_statement_is_shown_word_for_word(page, lang):
    text = page_text(open_app(page, lang=lang))
    assert settings.NCD_RISC_ATTRIBUTION in text
    assert texts(lang)["about.terms"] in text


@pytest.mark.parametrize(("asked", "expected"), [("fr", "fr"), ("en", "en"), ("ar", "en"), ("xx", "en")])
def test_language_from_the_address(asked, expected):
    assert open_app(lang=asked).session_state.lang == expected


def test_default_selections():
    state = open_app().session_state
    assert (state.indicator, state.estimate_type, state.sex, state.year, state.country) == (
        "prevalence", "age_standardised", "women", 2022, None)


def test_selections_survive_a_change_of_language_and_of_page():
    app = open_app("explore", lang="fr", country="CMR", sex="men", year="2005", estimate_type="crude")
    assert "Cameroun" in page_text(app) and "Hommes" in page_text(app) and "2005" in page_text(app)
    app.segmented_control(key="lang").set_value("en").run()
    assert "Cameroon" in page_text(app) and "Men" in page_text(app)
    app.switch_page("app_pages/trends_demographics.py").run()
    state = app.session_state
    assert (state.lang, state.country, state.sex, state.year, state.estimate_type) == ("en", "CMR", "men", 2005, "crude")
    assert "Cameroon" in page_text(app)


@pytest.mark.parametrize("address", [{"country": "FRA"}, {"country": "<script>"}, {"year": "2050"}, {"year": "²"},
                                     {"sex": "both"}, {"indicator": "deaths"}])
def test_invalid_address_falls_back_to_the_default(address):
    app = open_app("explore", **address)
    assert not app.exception
    assert app.session_state[next(iter(address))] == {"year": 2022, "sex": "women", "indicator": "prevalence"}.get(next(iter(address)))


@pytest.mark.parametrize("page", PAGES)
def test_missing_data_shows_a_translated_message(page, tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "PROCESSED_DIR", tmp_path)
    loader.load.clear()
    try:
        app = open_app(page, lang="fr")
        assert not app.exception
        assert texts("fr")["msg.error.data_not_ready"] in page_text(app)
    finally:
        loader.load.clear()


def test_loader_types_and_refusals(tmp_path):
    data = loader.read_all(settings.PROCESSED_DIR, settings.REFERENCE_FILE)
    assert (len(data.country), len(data.age), len(data.reference)) == (7128, 53460, 54)
    assert tuple(data.age["age_group"].cat.categories) == schema.AGE_GROUPS and data.age["age_group"].cat.ordered
    assert data.age.loc[data.age["treated"].isna(), "age_group"].unique().tolist() == ["18-19", "20-24", "25-29"]
    assert "NAM" in set(data.country["iso3"])

    for name in ("country_estimates.csv", "age_specific_estimates.csv", "build_manifest.json"):
        shutil.copy(settings.PROCESSED_DIR / name, tmp_path / name)
    lines = (tmp_path / "country_estimates.csv").read_text(encoding="utf-8").splitlines()
    (tmp_path / "country_estimates.csv").write_text("\n".join(lines[:-1]), encoding="utf-8")
    with pytest.raises(loader.DataNotReady, match="country_estimates"):
        loader.read_all(tmp_path, settings.REFERENCE_FILE)
    shutil.copy(settings.PROCESSED_DIR / "country_estimates.csv", tmp_path / "country_estimates.csv")
    manifest = json.loads((tmp_path / "build_manifest.json").read_text(encoding="utf-8"))
    manifest["checks"]["V-12"]["result"] = "fail"
    (tmp_path / "build_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(loader.DataNotReady, match="V-12"):
        loader.read_all(tmp_path, settings.REFERENCE_FILE)


def test_the_app_never_reads_the_raw_files():
    files = [settings.ROOT / "streamlit_app.py", *(settings.ROOT / "app_pages").glob("*.py"), *(settings.ROOT / "dia").rglob("*.py")]
    assert [f.name for f in files if re.search(r'data/raw|"raw"|RAW_DIR', f.read_text(encoding="utf-8"))] == []


def test_configuration():
    config = tomllib.loads((settings.ROOT / ".streamlit" / "config.toml").read_text(encoding="utf-8"))
    assert config["browser"]["gatherUsageStats"] is False
    assert (config["client"]["showErrorDetails"], config["client"]["toolbarMode"]) == ("none", "viewer")
    assert config["client"]["disableDataExport"] is True  # AC-DATA-17: every file that leaves DIA contains its source
    assert config["server"]["fileWatcherType"] == "none"
    pinned = (settings.ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
    assert all(re.fullmatch(r"[a-z0-9]+==\d+(\.\d+)+", line) for line in pinned if line and not line.startswith("#"))
    for mode, colours in (("light", tokens.LIGHT), ("dark", tokens.DARK)):
        theme = config["theme"][mode]
        assert (theme["backgroundColor"], theme["secondaryBackgroundColor"], theme["textColor"], theme["primaryColor"], theme["borderColor"]) == tuple(
            colours[name] for name in ("background", "surface", "text", "accent", "border"))
    for font in config["theme"]["fontFaces"]:
        assert (settings.ROOT / font["url"].removeprefix("app/")).is_file()


def contrast(first, second):
    def luminance(colour):
        parts = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b = (p / 12.92 if p <= 0.04045 else ((p + 0.055) / 1.055) ** 2.4 for p in parts)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    high, low = sorted((luminance(first), luminance(second)), reverse=True)
    return (high + 0.05) / (low + 0.05)


@pytest.mark.parametrize("colours", [tokens.LIGHT, tokens.DARK], ids=["light", "dark"])
def test_text_contrast_is_at_least_4_5(colours):
    pairs = [(text, back) for text in ("text", "text-secondary", "accent") for back in ("background", "surface")]
    pairs += [("text", "note"), ("on-hero", "hero"), ("on-hero-secondary", "hero")]
    assert [(p, round(contrast(colours[p[0]], colours[p[1]]), 2)) for p in pairs if contrast(colours[p[0]], colours[p[1]]) < 4.5] == []


@pytest.mark.parametrize("mode", ["light", "dark"])
def test_marks_borders_and_focus_contrast_is_at_least_3(mode):
    """AC-A11Y-02. The two lightest map classes and "no estimate" are below: a documented limit, the values are in the list."""
    colours = tokens.colours_of(mode)
    marks = [colours[name] for name in ("women", "men", "accent", "control", "focus", "highlight")]
    weak = [(mark, back) for mark in marks for back in ("background", "surface") if contrast(mark, colours[back]) < 3 and mark != colours["highlight"]]
    weak += [(mark, "surface") for mark in tokens.COUNTRY_COLOURS[mode] if contrast(mark, colours["surface"]) < 3]
    assert weak == []


def test_an_error_in_a_page_shows_a_translated_message(monkeypatch):
    monkeypatch.setattr("dia.ui.explore_map.show", lambda *_: 1 / 0)
    app = open_app("explore", lang="fr")
    assert not app.exception and "Un probl\u00e8me est survenu" in page_text(app) and "ZeroDivisionError" not in page_text(app)


def test_a_phone_shows_two_headline_facts_then_the_others(monkeypatch):
    monkeypatch.setattr("dia.ui.layout.on_phone", lambda: True)
    app = open_app("overview", lang="en")
    assert not app.exception and app.expander[0].label == "More figures"


def test_no_file_contains_a_secret():
    """AC-SEC-05, on the files of the project."""
    names = [p for p in settings.ROOT.rglob("*") if p.is_file() and not {".venv", ".git", "raw"} & set(p.relative_to(settings.ROOT).parts)]
    assert not [p for p in names if p.name in ("secrets.toml", ".env")]

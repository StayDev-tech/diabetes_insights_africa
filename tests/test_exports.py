"""Downloaded files (AC-DL-01 to 08) and the About the Data texts (AC-ABT)."""
import io
import re
import zipfile
from decimal import ROUND_HALF_UP, Decimal

import pandas as pd
import pytest
from PIL import Image

from dia import exports, methods, schema, settings
from dia.data import loader
from dia.exports.tables import SOURCE, percentages
from dia.i18n.lookup import language
from scripts.check_translations import FORBIDDEN
from tests.test_app import open_app, page_text

CONTENT = settings.TRANSLATIONS_DIR / "content"


@pytest.fixture(scope="module")
def data():
    return loader.read_all(settings.PROCESSED_DIR, settings.REFERENCE_FILE)


@pytest.fixture(scope="module")
def names(data):
    return dict(zip(data.reference["iso3"], data.reference["name_fr"], strict=True))


def opened(archive):
    """The table, exactly as text, and the explanations."""
    with zipfile.ZipFile(io.BytesIO(archive)) as file:
        csv_name, text_name = file.namelist()
        raw = file.read(csv_name)
        assert raw.startswith(b"\xef\xbb\xbf") and csv_name.isascii()
        return pd.read_csv(io.BytesIO(raw), dtype=str, keep_default_na=False, encoding="utf-8-sig"), file.read(text_name).decode("utf-8-sig")


@pytest.mark.parametrize("table", ["country", "age"])
def test_every_exported_value_is_the_stored_value_times_100(data, names, table):
    processed = getattr(data, table)
    exported = exports.full_table(processed, names)
    assert len(exported) == len(processed)
    for column in schema.VALUES:
        for stored, shown in zip(processed[column], exported[f"{column}_pct"], strict=True):
            if pd.isna(stored):
                assert pd.isna(shown)
            else:
                assert Decimal(repr(shown)) == (Decimal(repr(stored)) * 100).quantize(Decimal("0.0001"), ROUND_HALF_UP)


def test_halves_are_rounded_away_from_zero():
    assert list(percentages([0.12345650, -0.12345650, 0.1234564, 1, 0])) == [12.3457, -12.3457, 12.3456, 100, 0]


def test_zip_file_holds_the_table_and_its_explanations(data, names):
    build = lambda: exports.full_table(data.age[data.age["iso3"] == "CIV"], names)  # noqa: E731
    table, text = opened(exports.zip_file(build, "dia_test", "Contenu du fichier", data.manifest, "fr"))
    assert len(table) == 2 * 33 * 15 and set(table["country"]) == {names["CIV"]}
    assert set(table["source"]) == {SOURCE}
    young = table["age_group"].isin(schema.AGE_GROUPS_WITHOUT_TREATMENT)
    assert set(table.loc[young, "treated_pct"]) == {""} and "" not in set(table.loc[~young, "treated_pct"])
    assert "Contenu du fichier" in text


@pytest.mark.parametrize("lang", settings.RELEASED_LANGUAGES)
def test_documentation_has_everything_needed_to_reuse_the_data(data, lang):
    text = exports.documentation(data.manifest, lang)
    for needed in (settings.NCD_RISC_CITATION, settings.NCD_RISC_ATTRIBUTION, settings.NCD_RISC_TERMS, "1990\u20132022", "0.1.0", "95", "18", "30",
                   settings.NCD_RISC_DOWNLOAD_URL, *(file["sha256"] for file in data.manifest["raw_files"])):
        assert needed in text
    assert language() == "en"  # the language is fixed only while the file is built


def test_every_column_is_explained(data, names):
    rows = methods.by_country(data.country, "treated", "women", 2022, "crude")
    pairs = methods.pair(rows, methods.by_country(data.country, "treated", "men", 2022, "crude"))
    summary = {("middle_africa", "women"): methods.summarise(rows[rows["m49_subregion_key"] == "middle_africa"])}
    tables = [exports.estimates(rows, names, "treated", "crude"), exports.comparison(pairs, names, "treated", "crude", "women", "men", year=2022),
              exports.subregion_medians(summary, "treated", "crude", 2022), exports.full_table(data.age[:5], names), exports.reference_table(data.reference)]
    for table in tables:
        explained = re.findall(r"^([a-z0-9_*]+): ", exports.documentation(data.manifest, "en", "x", table.columns), re.MULTILINE)
        for column in table.columns:
            assert any(re.fullmatch(name.replace("*", ".*"), column) for name in explained), column


def test_view_table_holds_exactly_the_rows_shown(data, names):
    rows = methods.all_over_time(data.country, "prevalence", "men", "crude", ["CMR", "KEN"], (2000, 2010))
    table = exports.estimates(rows, names, "prevalence", "crude")
    assert list(table.columns) == ["iso3", "country", "m49_subregion", "sex", "year", "estimate_type", "prevalence_pct", "prevalence_lower_pct", "prevalence_upper_pct", "source"]
    assert len(table) == 22 and set(table["iso3"]) == {"CMR", "KEN"} and set(table["sex"]) == {"men"} and (table["year"].min(), table["year"].max()) == (2000, 2010)


def test_image_has_a_white_border_and_the_expected_size(data):
    from functools import partial

    from dia import charts
    if not exports.images_available():
        pytest.skip("Chrome is not on this computer")
    by_sex = {sex: methods.over_time(data.country, "prevalence", sex, "age_standardised", "CMR") for sex in schema.SEXES}
    draw = partial(charts.trend, by_sex, "age_standardised", limits=(0, 40))
    image = Image.open(io.BytesIO(exports.chart_png(draw, "fr", "Titre", "Contexte", [("circle", "#0E8F86", "Femmes")])))
    assert image.format == "PNG" and image.width == 2400 and image.height > 1000
    assert {image.convert("RGB").getpixel(corner) for corner in ((0, 0), (2399, 0), (0, image.height - 1))} == {(255, 255, 255)}


def test_long_texts_exist_in_every_language_with_safe_wording():
    names = sorted(path.name for path in (CONTENT / "en").glob("*.md"))
    for lang in settings.RELEASED_LANGUAGES:
        assert sorted(path.name for path in (CONTENT / lang).glob("*.md")) == names
        for name in names:
            source, text = ((CONTENT / code / name).read_text(encoding="utf-8") for code in ("en", lang))
            assert not re.search(FORBIDDEN[lang], text, re.IGNORECASE) and not re.search(r"<[a-zA-Z/]", text), name
            assert text.count("\n- ") == source.count("\n- ") and text.count("**") == source.count("**"), name
            assert re.findall(r"\]\((.*?)\)", text) == re.findall(r"\]\((.*?)\)", source)


@pytest.mark.parametrize("lang", settings.RELEASED_LANGUAGES)
def test_about_page_lists_the_54_states(data, lang):
    app = open_app("about", lang=lang)
    assert not app.exception and len(app.expander) == 8
    table = app.dataframe[0].value
    assert set(table["ISO3"]) == set(data.reference["iso3"]) and len(table) == 54


def test_closed_gate_removes_every_data_download(monkeypatch):
    monkeypatch.setattr(settings, "CSV_DOWNLOADS_ENABLED", False)
    for page, address in (("downloads", {}), ("explore", {"view": "profile", "country": "CMR"}), ("trends", {})):
        app = open_app(page, lang="en", **address)
        labels = [button.proto.label for button in app.get("download_button")]
        assert not app.exception and not any("CSV" in label or label == "Download" for label in labels), labels
    assert "Data downloads are not available" in page_text(open_app("downloads", lang="en"))


@pytest.mark.parametrize(("page", "address", "n"), [("downloads", {}, 4), ("explore", {"view": "map"}, 2), ("explore", {"view": "profile", "country": "CMR"}, 6),
                                                    ("explore", {"view": "compare", "compare": "CMR,NGA"}, 5), ("explore", {"view": "subregions"}, 6),
                                                    ("trends", {}, 5), ("trends", {"trend_view": "sexes"}, 2), ("trends", {"trend_view": "ages", "country": "CMR"}, 2)])
def test_every_view_offers_its_downloads(page, address, n):
    app = open_app(page, lang="fr", **address)
    assert not app.exception and len(app.get("download_button")) == n

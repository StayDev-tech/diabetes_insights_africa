"""The PDF country profile (AC-DL-09)."""
import re

import pytest
from PIL import Image

from dia import exports, settings
from dia.data import loader
from dia.exports import images, profile_pdf
from tests.test_app import open_app


@pytest.fixture(scope="module")
def data():
    return loader.read_all(settings.PROCESSED_DIR, settings.REFERENCE_FILE)


@pytest.fixture
def written(monkeypatch):
    """Every text written in the file. The charts are replaced by empty images of the same size, so that the test is fast."""
    texts = []
    monkeypatch.setattr(profile_pdf, "draw_figure", lambda figure, width, scale: Image.new("RGB", (round(width), round(figure.layout.height)), "white"))
    original = profile_pdf._Page.write_text
    monkeypatch.setattr(profile_pdf._Page, "write_text", lambda page, text, *args, **options: (texts.append((page.page_no(), text)), original(page, text, *args, **options))[1])
    return texts


def pages(content):
    return len(re.findall(rb"/Type /Page\b(?!s)", content))


@pytest.mark.parametrize("lang", settings.RELEASED_LANGUAGES)
def test_three_pages_for_every_country_with_the_source_on_each(data, written, lang):
    for iso3 in data.reference["iso3"] if lang == "fr" else ("COD", "SSD", "STP", "TZA"):  # French texts are the longest
        written.clear()
        content = exports.country_pdf(data, iso3, 1990, "crude", lang)  # crude: the longest notes
        assert content.startswith(b"%PDF") and pages(content) == 3, iso3
        assert {page for page, text in written if settings.NCD_RISC_ATTRIBUTION in text} == {1, 2, 3}
        official = data.reference.set_index("iso3").at[iso3, f"name_{lang}"]
        assert (1, official) in written


def test_every_letter_exists_in_the_fonts(data, written):
    from fontTools.ttLib import TTFont
    for lang in settings.RELEASED_LANGUAGES:
        for iso3 in ("CIV", "STP", "SSD", "COD"):
            exports.country_pdf(data, iso3, 2022, "age_standardised", lang)
    needed = {ord(letter) for _, text in written for letter in text}
    for file in profile_pdf.FONTS.values():
        assert not {hex(code) for code in needed - set(TTFont(settings.ROOT / "static" / "fonts" / file).getBestCmap())}


def test_values_of_cameroon_as_in_the_original_file(data, written):
    exports.country_pdf(data, "CMR", 2022, "age_standardised", "fr")
    texts = [text for _, text in written]
    for value in ("18,8\u202f%", "16,5\u202f%", "12,6\u202f%", "16,7\u202f%"):  # read in the NCD-RisC file, 2022
        assert value in texts
    assert not any("None" in text or "nan" in text.split() for text in texts)


def test_south_sudan_note_only_for_south_sudan(data, written):
    from dia.i18n import t
    for iso3, expected in (("SSD", True), ("SDN", False)):
        written.clear()
        exports.country_pdf(data, iso3, 2022, "age_standardised", "en")
        assert any(text == t("profile.south_sudan", "en") for _, text in written) is expected


def test_real_file_with_charts(data):
    if not images.images_available():
        pytest.skip("Chrome is not on this computer")
    content = exports.country_pdf(data, "COD", 2022, "age_standardised", "en")
    assert pages(content) == 3 and content.count(b"/Subtype /Image") >= 5  # the logo and four charts
    assert b"/FontFile2" in content and b"/Lang (en)" in content


@pytest.mark.parametrize("lang", settings.RELEASED_LANGUAGES)
def test_buttons(lang):
    for page, address in (("explore", {"view": "profile", "country": "KEN"}), ("downloads", {"country": "KEN"})):
        app = open_app(page, lang=lang, **address)
        assert not app.exception and sum("PDF" in button.proto.label for button in app.get("download_button")) == 1
    app = open_app("downloads", lang=lang)
    assert not app.exception and not any("PDF" in button.proto.label for button in app.get("download_button"))

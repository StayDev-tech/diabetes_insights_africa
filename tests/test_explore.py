"""Explore Africa and the headline facts, run without a browser (AC-OVR-02, AC-EXP-01 to 12)."""
import re

import pytest

from dia import charts, methods, schema, settings
from dia.charts.map import SMALL_ISLANDS
from dia.data import loader
from dia.i18n.format import percent
from dia.i18n.lookup import texts
from dia.i18n.sentences import change_sentence, highest_and_lowest
from dia.methods.estimates import Estimate
from tests.test_app import open_app, page_text


@pytest.fixture(scope="module")
def data():
    return loader.read_all(settings.PROCESSED_DIR, settings.REFERENCE_FILE)


@pytest.mark.parametrize("lang", settings.RELEASED_LANGUAGES)
@pytest.mark.parametrize("indicator", ["prevalence", "treated"])
@pytest.mark.parametrize("address", [{"view": "map"}, {"view": "profile"}, {"view": "profile", "country": "SSD", "year": "1990"}, {"view": "compare"},
                                     {"view": "compare", "compare": "CMR,NGA,EGY,KEN,ZAF", "estimate_type": "crude"}, {"view": "subregions", "year": "2000"}])
def test_every_view_opens(address, indicator, lang):
    app = open_app("explore", lang=lang, indicator=indicator, **address)
    assert not app.exception
    assert texts(lang)["msg.error.unexpected"] not in page_text(app)
    assert app.session_state.view == address["view"]


def test_headline_facts_show_the_calculated_values(data):
    text = page_text(open_app(lang="en"))
    for sex in schema.SEXES:
        s = methods.summarise(methods.by_country(data.country, "prevalence", sex, 2022, "age_standardised"))
        assert all(percent(v, "en") in text for v in (s.median, s.lowest, s.highest))
    assert "Median of country estimates" in text and "2 and 3" in text and "54 and 54" in text


def test_profile_shows_women_and_men_apart_with_their_intervals(data):
    text = page_text(open_app("explore", lang="en", view="profile", country="CMR"))
    for indicator in ("prevalence", "treated"):
        for sex in schema.SEXES:
            e = methods.one(data.country, indicator, sex, 2022, "age_standardised", "CMR")
            assert percent(e.value, "en") in text
            assert f"95% interval: {percent(e.lower, 'en')} – {percent(e.upper, 'en')}" in text


def test_a_country_can_be_opened_and_added_to_the_comparison():
    app = open_app("explore", lang="fr", compare="NGA")
    app.selectbox(key="country_map_fr").set_value("CMR").run()
    assert (app.session_state.view, app.session_state.country) == ("profile", "CMR")
    app.button(key="add_to_compare").click().run()
    assert (app.session_state.view, app.session_state.compare) == ("compare", ("NGA", "CMR"))
    app.segmented_control(key="lang").set_value("en").run()
    assert not app.exception and app.multiselect(key="compare_en").value == ["NGA", "CMR"]


def test_filters_can_be_reset_and_are_kept_between_views():
    app = open_app("explore", lang="en")
    app.segmented_control(key="indicator").set_value("treated").run()
    app.slider(key="year").set_value(2001).run()
    app.segmented_control(key="view").set_value("subregions").run()
    app.segmented_control(key="view").set_value("profile").run()
    app.segmented_control(key="view").set_value("map").run()
    assert (app.session_state.indicator, app.session_state.year) == ("treated", 2001)
    app.button(key="reset_indicator").click().run()
    assert (app.session_state.indicator, app.session_state.year) == ("prevalence", 2022)


def test_a_country_keeps_its_colour_when_another_is_removed():
    app = open_app("explore", lang="en", view="compare", compare="CMR,NGA,EGY")
    assert app.session_state.compare_slots == {"CMR": 0, "NGA": 1, "EGY": 2}
    app.multiselect(key="compare_en").set_value(["NGA", "EGY", "KEN"]).run()
    assert app.session_state.compare_slots == {"NGA": 1, "EGY": 2, "KEN": 0}


def test_an_address_cannot_compare_more_than_five_or_unknown_countries():
    state = open_app("explore", view="compare", compare="CMR,FRA,CMR,NGA,EGY,KEN,ZAF,DZA").session_state
    assert state.compare == ("CMR", "NGA", "EGY", "KEN", "ZAF")


@pytest.mark.parametrize(("region", "n"), schema.SUBREGIONS.values())
def test_subregion_filter_lists_exactly_its_countries(data, region, n):
    app = open_app("explore", lang="en")
    app.selectbox(key="subregion").set_value(region).run()
    reference = data.reference[data.reference["m49_subregion_key"] == region]
    assert len(reference) == n
    assert set(app.dataframe[0].value.iloc[:, 0]) == set(reference["name_short_en"])


@pytest.mark.parametrize("mode", ["light", "dark"])
def test_the_map_shows_the_54_countries_and_no_estimate_for_western_sahara(data, mode):
    rows = methods.by_country(data.country, "prevalence", "men", 2005, "age_standardised")
    names = dict(zip(data.reference["iso3"], data.reference["name_short_en"], strict=True))
    empty, areas, selected, islands = charts.africa_map(rows, names, "prevalence", "age_standardised", mode, "CMR").data
    assert list(empty.locations) == ["ESH"] and empty.text[0] == "No estimate in the NCD-RisC dataset"
    assert set(areas.locations) == set(names) and list(selected.locations) == ["CMR"]
    assert set(islands.customdata) == set(SMALL_ISLANDS)
    level = dict(zip(areas.locations, areas.z, strict=True))
    assert level["CMR"] == methods.map_class(rows.set_index("iso3").at["CMR", "value"], "prevalence")


def test_generated_sentences_only_describe_the_intervals():
    low, high, near = Estimate(0.10, 0.08, 0.12), Estimate(0.20, 0.15, 0.25), Estimate(0.13, 0.11, 0.16)
    assert change_sentence("women", 1990, low, 2022, high) == (
        "Women: the estimate is higher in 2022, 20.0% (15.0–25.0), than in 1990, 10.0% (8.0–12.0). "
        "The difference is +10.0 percentage points. Their uncertainty intervals do not overlap.")
    assert change_sentence("men", 1990, near, 2022, low).endswith("The difference is −3.0 percentage points. Their uncertainty intervals overlap.")
    names = {"A": "Aland", "B": "Bland"}
    assert "Highest estimate: Bland (20.0%). Lowest estimate: Aland (10.0%)." in highest_and_lowest("women", 2022, {"A": low, "B": high}, names)
    assert "both round to 10.0%" in highest_and_lowest("women", 2022, {"A": low, "B": Estimate(0.1001, 0.08, 0.12)}, names)
    for lang in settings.RELEASED_LANGUAGES:
        generated = " ".join(v for k, v in texts(lang).items() if k.startswith(("change.", "compare.", "intervals.", "profile.", "overview.fact")))
        assert not re.search(r"statisti(cally|quement)|clearly|clairement|proven|prouvé|signific", generated, re.IGNORECASE)

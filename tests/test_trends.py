"""Trends & Demographics, run without a browser (AC-TRD-01 to 07)."""
import pytest

from dia import charts, methods, schema, settings
from dia.data import loader
from dia.ui import layout
from dia.i18n.format import age_group, with_interval
from dia.i18n.lookup import texts
from tests.test_app import open_app, page_text


@pytest.fixture(scope="module")
def data():
    return loader.read_all(settings.PROCESSED_DIR, settings.REFERENCE_FILE)


@pytest.mark.parametrize("lang", settings.RELEASED_LANGUAGES)
@pytest.mark.parametrize("indicator", ["prevalence", "treated"])
@pytest.mark.parametrize("address", [{"scope": "africa"}, {"scope": "subregion", "period": "2000,2010"}, {"scope": "country"}, {"scope": "country", "country": "SSD"},
                                     {"scope": "countries", "compare": "CMR,NGA,EGY,KEN,ZAF", "estimate_type": "crude"}, {"scope": "countries"},
                                     {"period": "2000,2000"}, {"period": "2021,2022"}, {"trend_view": "sexes", "year": "1990"}, {"trend_view": "ages"},
                                     {"trend_view": "ages", "country": "CMR", "year": "2005"}])
def test_every_view_opens(address, indicator, lang):
    app = open_app("trends", lang=lang, indicator=indicator, **address)
    assert not app.exception
    assert texts(lang)["msg.error.unexpected"] not in page_text(app)


def test_first_view_is_all_of_africa_and_never_empty():
    app = open_app("trends", lang="en")
    text = page_text(app)
    assert (app.session_state.trend_view, app.session_state.scope, app.session_state.period) == ("time", "africa", (1990, 2022))
    assert "Median of the 54 country estimates" in text and "in 54 of 54 countries" in text
    assert "smoothed model" in text and texts("en")["method.equal_weight.africa"] in text


def test_change_of_one_country_uses_the_chosen_years(data):
    text = page_text(open_app("trends", lang="en", country="CMR", period="2000,2015"))  # a country in the address opens its own trend
    for sex in schema.SEXES:
        for year in (2000, 2015):
            assert with_interval(*methods.one(data.country, "prevalence", sex, year, "age_standardised", "CMR"), "en") in text
    assert "percentage points" in text and "uncertainty intervals" in text


@pytest.mark.parametrize(("address", "shown"), [({"scope": "africa"}, True), ({"scope": "countries", "compare": "CMR,NGA"}, True), ({"trend_view": "sexes"}, True),
                                                ({"scope": "country", "country": "CMR"}, False)])
def test_crude_values_are_never_compared_without_a_note(address, shown):
    note = texts("en")["method.crude"]
    assert (note in page_text(open_app("trends", lang="en", estimate_type="crude", **address))) is shown
    assert note not in page_text(open_app("trends", lang="en", **address))


def test_women_and_men_are_counted_and_ordered(data):
    women, men = (methods.by_country(data.country, "prevalence", s, 2022, "age_standardised").set_index("iso3").sort_index() for s in schema.SEXES)
    higher = int((women["value"] > men["value"]).sum())
    app = open_app("trends", lang="en", trend_view="sexes")
    assert f"higher for women than for men in {higher} of 54 countries" in page_text(app)
    table = app.dataframe[0].value
    gaps = list(table["Difference (points)"])
    assert len(gaps) == 54 and gaps == sorted(gaps, reverse=True)
    assert gaps[0] == pytest.approx((women["value"] - men["value"]).max())


def test_a_phone_starts_with_one_subregion(monkeypatch):
    monkeypatch.setattr(layout, "on_phone", lambda: True)
    app = open_app("trends", lang="en", trend_view="sexes")
    assert not app.exception and app.selectbox(key="sexes_subregion").value == "northern_africa" and len(app.dataframe[0].value) == 6
    app.selectbox(key="sexes_subregion").set_value(None).run()
    assert len(app.dataframe[0].value) == 54


def test_age_groups_are_in_order_and_treatment_starts_at_30(data):
    app = open_app("trends", lang="en", trend_view="ages", country="CMR", indicator="treated")
    text = page_text(app)
    assert texts("en")["ages.treated"] in text and texts("en")["estimate_type.age_standardised.name"] not in text
    for indicator, n in (("prevalence", 15), ("treated", 12)):
        by_sex = {s: methods.by_age(data.age, indicator, s, 2022, "CMR") for s in schema.SEXES}
        axis = charts.age_profile(by_sex, "Cameroon", "light", (0, 60)).layout.xaxis
        assert list(axis.ticktext) == [age_group(g) for g in schema.AGE_GROUPS[-n:]]


def test_age_groups_can_be_compared_between_two_years():
    app = open_app("trends", lang="fr", trend_view="ages", country="CMR")
    app.selectbox(key="other_year").set_value(1990).run()
    assert not app.exception and page_text(app).count("estimation la plus \u00e9lev\u00e9e est celle") == 4


@pytest.mark.parametrize("wrong", ["2010,2000", "1980,2022", "2000", "a,b", "2000,2001,2002"])
def test_a_wrong_period_in_the_address_is_ignored(wrong):
    assert open_app("trends", lang="en", period=wrong).session_state.period == (1990, 2022)


def test_year_axis_goes_from_the_earliest_to_the_latest(data):
    by_sex = {s: methods.over_time(data.country, "prevalence", s, "age_standardised", "CMR", (1995, 2020)) for s in schema.SEXES}
    axis = charts.trend(by_sex, "age_standardised", "light", (0, 40)).layout.xaxis
    assert axis.range[0] < axis.range[1] and (axis.tickvals[0], axis.tickvals[-1]) == (1995, 2020)


def test_selections_are_shared_with_explore_africa():
    app = open_app("trends", lang="en", scope="country")
    app.selectbox(key="country_trends_en").set_value("KEN").run()
    assert app.session_state.country == "KEN"
    app.button(key="open_profile").click().run()
    assert not app.exception and app.session_state.view == "profile"

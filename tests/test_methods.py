"""Methods, on small examples checked by hand and on the raw NCD-RisC file (AC-SCI-01, 09, 10, 11, 12)."""
import csv
import statistics

import pandas as pd
import pytest

from dia import methods, schema, settings
from dia.data import loader
from dia.methods.estimates import Estimate
from pipeline.build_processed_data import RAW_DIR

RAW_FILE = RAW_DIR / "NCD_RisC_Lancet_2024_Diabetes_age_standardised_countries.csv"


@pytest.fixture(scope="module")
def data():
    return loader.read_all(settings.PROCESSED_DIR, settings.REFERENCE_FILE)


@pytest.mark.parametrize(("first", "second", "expected"), [
    ((0.10, 0.20), (0.30, 0.40), False), ((0.10, 0.30), (0.20, 0.40), True), ((0.10, 0.40), (0.20, 0.30), True),
    ((0.10, 0.20), (0.20, 0.30), True), ((0.10, 0.20), (0.10, 0.20), True)],
    ids=["separate", "partly", "nested", "touching", "identical"])
def test_overlap(first, second, expected):
    a, b = (Estimate(sum(bounds) / 2, *bounds) for bounds in (first, second))
    assert methods.overlap(a, b) is expected and methods.overlap(b, a) is expected


@pytest.mark.parametrize("sex", ["both", "all", None, ("women", "men"), ["women", "men"]])
def test_sexes_can_never_be_combined(data, sex):
    with pytest.raises(methods.MethodError):
        methods.by_country(data.country, "prevalence", sex, 2022, "age_standardised")


def test_a_summary_refuses_two_sexes_or_two_years(data):
    women, men = (methods.by_country(data.country, "prevalence", s, 2022, "age_standardised") for s in schema.SEXES)
    earlier = methods.by_country(data.country, "prevalence", "women", 1990, "age_standardised")
    for mixed in (pd.concat([women, men]), pd.concat([women, earlier])):
        with pytest.raises(methods.MethodError):
            methods.summarise(mixed)


def test_summary_by_hand():
    rows = pd.DataFrame({"iso3": list("ABCD"), "sex": "women", "year": 2022, "value": [0.10, 0.40, 0.20, 0.31]})
    assert methods.summarise(rows) == (4, pytest.approx(0.255), 0.10, "A", 0.40, "B")
    assert methods.summarise(rows[:3]).median == 0.20


def test_map_classes_by_hand():
    assert [methods.map_class(v, "prevalence") for v in (0, 0.0499, 0.05, 0.2999)] == [0, 0, 1, 5]
    assert [methods.map_class(v, "treated") for v in (0.0999, 0.10, 0.599)] == [0, 1, 5]
    with pytest.raises(ValueError, match="outside"):
        methods.map_class(0.30, "prevalence")


@pytest.mark.parametrize("indicator", methods.CLASS_STEP)
def test_map_classes_cover_every_estimate_and_none_is_always_empty(data, indicator):
    for _, rows in data.country.groupby("estimate_type"):
        assert set(rows[indicator].map(lambda v: methods.map_class(v, indicator))) == set(range(6))


# --- Independent recalculation from the raw file, without pandas and without DIA's own functions ---
@pytest.fixture(scope="module")
def raw(data):
    if not RAW_FILE.exists():
        pytest.skip("the raw NCD-RisC files are not on this computer")
    names = {row.iso3: row.m49_subregion_key for row in data.reference.itertuples()}
    with open(RAW_FILE, encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        header = next(reader)
        iso, sex, year = header.index("ISO"), header.index("Sex"), header.index("Year")
        start = next(i for i, h in enumerate(header) if h.startswith("Prevalence of diabetes"))
        return {(r[iso], r[sex].lower(), int(r[year])): tuple(float(x) for x in r[start:start + 3])
                for r in reader if r[iso] in names}, names


@pytest.mark.parametrize("sex", schema.SEXES)
def test_headline_and_subregion_summaries_match_the_raw_file(data, raw, sex):
    values, regions = raw
    computed = methods.by_country(data.country, "prevalence", sex, 2022, "age_standardised")
    for region in (None, *(name for name, _ in schema.SUBREGIONS.values())):
        expected = {i: values[i, sex, 2022][0] for i, r in regions.items() if region in (None, r)}
        rows = computed if region is None else computed[computed["m49_subregion_key"] == region]
        low, high = min(expected, key=expected.get), max(expected, key=expected.get)
        assert methods.summarise(rows) == (len(expected), pytest.approx(statistics.median(expected.values()), abs=1e-14),
                                           expected[low], low, expected[high], high)


@pytest.mark.parametrize("sex", schema.SEXES)
def test_countries_with_a_higher_estimate_match_the_raw_file(data, raw, sex):
    values, regions = raw
    risen = sorted(i for i in regions if values[i, sex, 2022][0] > values[i, sex, 1990][0])
    apart = [i for i in risen if values[i, sex, 2022][1] > values[i, sex, 1990][2]]
    assert methods.higher(data.country, "prevalence", sex, "age_standardised", 1990, 2022) == (risen, apart)

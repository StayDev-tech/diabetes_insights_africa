"""Each check must really detect the problem it is responsible for.

A check that always passes would be useless, so every test here breaks a good table on purpose.
"""
import pytest

from dia import schema
from pipeline import build_processed_data as pipeline
from pipeline import checks


def failing(country, age, reference):
    return {check for check, problems in checks.processed_tables(country, age, reference).items() if problems}


def test_good_tables_have_no_problem(tables, reference):
    assert failing(*tables, reference) == set()


def replace_iso(t): t.loc[t["iso3"] == "CMR", "iso3"] = "FRA"
def wrong_year(t): t.loc[0, "year"] = 2023
def combined_sex(t): t.loc[0, "sex"] = "both"
def percentages(t): t.loc[0, "prevalence_upper"] = 12.5
def reversed_interval(t): t.loc[0, "prevalence_lower"] = t.loc[0, "prevalence_upper"] + 0.01
def lost_value(t): t.loc[0, "prevalence"] = None


@pytest.mark.parametrize(("damage", "expected"), [
    (replace_iso, "V-3"), (wrong_year, "V-4"), (combined_sex, "V-5"),
    (percentages, "V-9"), (reversed_interval, "V-10"), (lost_value, "V-11")])
def test_damage_is_detected(tables, reference, damage, expected):
    country = tables[0].copy()
    damage(country)
    assert expected in failing(country, tables[1], reference)


def test_lost_and_duplicated_rows_are_detected(tables, reference):
    country, age = tables
    assert "V-6" in failing(country.iloc[1:], age, reference)
    assert "V-7" in failing(country, age.iloc[1:], reference)
    duplicated = country.copy()
    duplicated.iloc[1] = duplicated.iloc[0]
    assert "V-8" in failing(duplicated, age, reference)


def test_invented_treatment_value_under_30_is_detected(tables, reference):
    age = tables[1].copy()
    age.loc[age["age_group"] == "18-19", "treated"] = 0.0  # a filled gap is not a real estimate
    assert "V-11" in failing(tables[0], age, reference)


def test_renamed_raw_column_is_detected():
    good = pipeline.AGE_SPECIFIC_COLUMNS
    assert len(good) == 11
    assert checks.raw_columns("file", good, good) == []
    assert checks.raw_columns("file", [*good[:-1], "new name"], good)
    assert checks.raw_columns("file", good[::-1], good)


RAW = "name,ISO,Sex,Year,Age,a,b,c,d,e,f\nX,CMR,Women,2022,18-19,0.1234567890123,0.1,0.2,NA,NA,NA\n"
GOOD = "iso3,sex,year,age_group," + ",".join(schema.VALUES) + "\nCMR,women,2022,18-19,0.1234567890123,0.1,0.2,,,\n"


@pytest.mark.parametrize(("processed", "n_problems"), [
    (GOOD, 0),
    (GOOD.replace("0.1234567890123", "0.1234567890124"), 1),  # last digit changed
    (GOOD.replace(",,,\n", ",0,,\n"), 1),                      # missing value filled with zero
    (GOOD.replace("0.1,0.2", "0.2,0.1"), 2),                   # bounds swapped
    (GOOD.replace("CMR", "TCD"), 2),                           # wrong country
])
def test_equality_with_raw(processed, n_problems):
    problems, _ = checks.equality_with_raw(processed, [(RAW, str)], schema.AGE_KEY, {"CMR", "TCD"})
    assert len(problems) == n_problems

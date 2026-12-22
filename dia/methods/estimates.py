"""Select estimates without ever mixing sexes, indicators or estimate types.

Every function returns the columns value, lower and upper: the point estimate and the bounds of its
95% uncertainty interval, as unrounded proportions from 0 to 1.
"""
from typing import NamedTuple

from dia import schema


class MethodError(ValueError):
    """A request that docs/methodology.md forbids."""


class Estimate(NamedTuple):
    value: float
    lower: float
    upper: float


def _check(name, given, allowed):
    if given not in allowed:  # refuses "both", a list of sexes, and so on
        raise MethodError(f"{name} must be exactly one of {allowed}, not {given!r}")


def _rename(rows, indicator, *keys):
    columns = {indicator: "value", f"{indicator}_lower": "lower", f"{indicator}_upper": "upper"}
    return rows[["iso3", "m49_subregion_key", "sex", "year", *keys, *columns]].rename(columns=columns)


def _select(table, indicator, sex, estimate_type):
    _check("indicator", indicator, ("prevalence", "treated"))
    _check("sex", sex, schema.SEXES)
    _check("estimate_type", estimate_type, schema.ESTIMATE_TYPES)
    return _rename(table[(table["sex"] == sex) & (table["estimate_type"] == estimate_type)], indicator)


def by_country(table, indicator, sex, year, estimate_type):
    """One row per country for one year, from the highest to the lowest point estimate."""
    rows = _select(table, indicator, sex, estimate_type)
    return rows[rows["year"] == year].sort_values(["value", "iso3"], ascending=[False, True]).reset_index(drop=True)


def all_over_time(table, indicator, sex, estimate_type, countries, span):
    """One row per country and year, for the years of `span`, both ends included."""
    rows = _select(table, indicator, sex, estimate_type)
    return rows[rows["iso3"].isin(countries) & rows["year"].between(*span)].sort_values(["iso3", "year"]).reset_index(drop=True)


def over_time(table, indicator, sex, estimate_type, iso3, span=(schema.YEARS[0], schema.YEARS[-1])):
    """One row per year for one country."""
    return all_over_time(table, indicator, sex, estimate_type, [iso3], span)


def one(table, indicator, sex, year, estimate_type, iso3):
    rows = over_time(table, indicator, sex, estimate_type, iso3)
    row = rows[rows["year"] == year].iloc[0]
    return Estimate(float(row["value"]), float(row["lower"]), float(row["upper"]))


def by_age(age_table, indicator, sex, year, iso3):
    """One row per age group, from the youngest. Treatment starts at 30: younger groups have no estimate and are left out."""
    _check("indicator", indicator, ("prevalence", "treated"))
    _check("sex", sex, schema.SEXES)
    rows = age_table[(age_table["iso3"] == iso3) & (age_table["sex"] == sex) & (age_table["year"] == year)]
    return _rename(rows, indicator, "age_group").dropna(subset=["value"]).sort_values("age_group").reset_index(drop=True)


def overlap(first, second):
    """Do two 95% intervals overlap? Unrounded bounds; intervals that only touch do overlap (NC-4)."""
    return bool(first.lower <= second.upper and second.lower <= first.upper)

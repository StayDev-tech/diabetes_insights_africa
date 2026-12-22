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


def _select(table, indicator, sex, estimate_type):
    for name, given, allowed in (("indicator", indicator, ("prevalence", "treated")), ("sex", sex, schema.SEXES),
                                 ("estimate_type", estimate_type, schema.ESTIMATE_TYPES)):
        if given not in allowed:  # refuses "both", a list of sexes, and so on
            raise MethodError(f"{name} must be exactly one of {allowed}, not {given!r}")
    rows = table[(table["sex"] == sex) & (table["estimate_type"] == estimate_type)]
    columns = {indicator: "value", f"{indicator}_lower": "lower", f"{indicator}_upper": "upper"}
    return rows[["iso3", "m49_subregion_key", "sex", "year", *columns]].rename(columns=columns)


def by_country(table, indicator, sex, year, estimate_type):
    """One row per country for one year, from the highest to the lowest point estimate."""
    rows = _select(table, indicator, sex, estimate_type)
    return rows[rows["year"] == year].sort_values(["value", "iso3"], ascending=[False, True]).reset_index(drop=True)


def over_time(table, indicator, sex, estimate_type, iso3):
    """One row per year for one country."""
    rows = _select(table, indicator, sex, estimate_type)
    return rows[rows["iso3"] == iso3].sort_values("year").reset_index(drop=True)


def one(table, indicator, sex, year, estimate_type, iso3):
    rows = over_time(table, indicator, sex, estimate_type, iso3)
    row = rows[rows["year"] == year].iloc[0]
    return Estimate(float(row["value"]), float(row["lower"]), float(row["upper"]))


def overlap(first, second):
    """Do two 95% intervals overlap? Unrounded bounds; intervals that only touch do overlap (NC-4)."""
    return bool(first.lower <= second.upper and second.lower <= first.upper)

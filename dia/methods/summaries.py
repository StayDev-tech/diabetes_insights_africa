"""Describe a group of countries by its distribution (docs/methodology.md, section 9).

Each country counts once, whatever its population. The result is never "the prevalence of the region",
and it has no uncertainty interval because NCD-RisC does not publish what would be needed to compute one.
"""
from typing import NamedTuple

from dia.methods.estimates import MethodError, by_country, overlap


class Summary(NamedTuple):
    n: int
    median: float
    lowest: float
    lowest_country: str
    highest: float
    highest_country: str


def summarise(rows):
    """Median, lowest and highest point estimate of the rows given by by_country()."""
    if rows["sex"].nunique() != 1 or rows["year"].nunique() != 1 or rows["iso3"].duplicated().any():
        raise MethodError("a summary needs one sex, one year and one row per country")
    low, high = rows.loc[rows["value"].idxmin()], rows.loc[rows["value"].idxmax()]
    return Summary(len(rows), float(rows["value"].median()), float(low["value"]), low["iso3"], float(high["value"]), high["iso3"])


def higher(table, indicator, sex, estimate_type, start, end):
    """Countries whose point estimate is higher in `end` than in `start`: (all of them, those whose intervals are apart)."""
    before, after = (by_country(table, indicator, sex, year, estimate_type).set_index("iso3") for year in (start, end))
    risen = sorted(iso3 for iso3 in after.index if after.at[iso3, "value"] > before.at[iso3, "value"])
    return risen, [iso3 for iso3 in risen if not overlap(before.loc[iso3], after.loc[iso3])]


def median_by_year(rows):
    """Median of the country estimates of each year. One sex only, and the same countries every year."""
    if rows["sex"].nunique() != 1 or rows.duplicated(["iso3", "year"]).any() or rows.groupby("year")["iso3"].nunique().nunique() != 1:
        raise MethodError("a yearly median needs one sex and the same countries every year")
    return rows.groupby("year")["value"].median()

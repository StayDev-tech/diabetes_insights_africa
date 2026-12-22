"""Compare two estimates of each country: two years, or women and men (docs/methodology.md, 7.1 and 7.5)."""
from decimal import Decimal

from dia.methods.estimates import MethodError


def difference(start, end):
    """end - start as a proportion, exact on the decimal numbers of the file (NC-3)."""
    return float(Decimal(repr(float(end))) - Decimal(repr(float(start))))


def pair(first, second):
    """One row per country: the columns of both tables (_a and _b), the difference b - a, and whether the intervals overlap."""
    if set(first["iso3"]) != set(second["iso3"]) or first["iso3"].duplicated().any() or second["iso3"].duplicated().any():
        raise MethodError("both tables need the same countries, once each")
    both = first.merge(second.drop(columns="m49_subregion_key"), on="iso3", suffixes=("_a", "_b"))
    both["difference"] = [difference(a, b) for a, b in zip(both["value_a"], both["value_b"], strict=True)]
    both["overlap"] = (both["lower_a"] <= both["upper_b"]) & (both["lower_b"] <= both["upper_a"])  # touching counts (NC-4)
    return both

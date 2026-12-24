"""Tables for download (docs/i18n_guidelines.md, section 13): English codes, percentages, one source column.

Column names and codes are the same in every language. Only the country name follows the active language.
"""
import numpy as np
import pandas as pd

from dia import schema

SOURCE = "NCD-RisC, Lancet 2024 (ncdrisc.org). Academic, non-commercial use only."  # stays with the rows if the files are separated


def percentages(values):
    """Proportions to percentages with at most 4 decimals, halves away from zero (NC-7). Missing stays missing."""
    scaled = np.asarray(values, dtype=float) * 100
    return np.sign(scaled) * np.floor(np.round(np.abs(scaled) * 10_000, 6) + 0.5) / 10_000


def _table(rows, names, **columns):
    table = pd.DataFrame({"iso3": rows["iso3"], "country": rows["iso3"].map(names), "m49_subregion": rows["m49_subregion_key"], **columns})
    return table.assign(source=SOURCE).reset_index(drop=True)


def _with_bounds(name, values):
    """`values`: the estimate, its lower and its upper bound."""
    return {f"{name}{part}_pct": percentages(v) for part, v in zip(("", "_lower", "_upper"), values, strict=True)}


def estimates(rows, names, indicator, estimate_type=None):
    """Rows chosen by dia.methods, for one indicator. Age-specific rows have an age group and no estimate type."""
    kind = {"age_group": rows["age_group"].astype(str)} if estimate_type is None else {"estimate_type": estimate_type}
    return _table(rows, names, sex=rows["sex"], year=rows["year"], **kind, **_with_bounds(indicator, (rows["value"], rows["lower"], rows["upper"])))


def full_table(processed, names):
    """A processed table, or some of its rows, with both indicators."""
    kind = "age_group" if "age_group" in processed else "estimate_type"
    return _table(processed, names, sex=processed["sex"], year=processed["year"], **{kind: processed[kind].astype(str)},
                  **_with_bounds("prevalence", (processed[c] for c in schema.PREVALENCE)), **_with_bounds("treated", (processed[c] for c in schema.TREATED)))


def comparison(pairs, names, indicator, estimate_type, first, second, **fixed):
    """The rows of methods.pair(). `first` and `second` are the codes of the two sides: two years, or women and men."""
    columns = dict(fixed)
    for code, side in ((first, "a"), (second, "b")):
        columns |= _with_bounds(f"{indicator}_{code}", (pairs[f"value_{side}"], pairs[f"lower_{side}"], pairs[f"upper_{side}"]))
    return _table(pairs, names, **columns, estimate_type=estimate_type, difference_points=percentages(pairs["difference"]),
                  intervals_overlap=pairs["overlap"].map({True: "yes", False: "no"}))


def subregion_medians(summaries, indicator, estimate_type, year):
    """`summaries` maps (sub-region, sex) to a methods.Summary."""
    return pd.DataFrame([{
        "m49_subregion": region, "sex": sex, "year": year, "estimate_type": estimate_type, "countries": s.n, f"{indicator}_median_pct": percentages(s.median),
        f"{indicator}_lowest_pct": percentages(s.lowest), "lowest_iso3": s.lowest_country, f"{indicator}_highest_pct": percentages(s.highest),
        "highest_iso3": s.highest_country, "source": SOURCE} for (region, sex), s in summaries.items()])


def reference_table(reference):
    """The 54 states, their sub-region and their names. Written by DIA, not taken from NCD-RisC."""
    return reference.copy()

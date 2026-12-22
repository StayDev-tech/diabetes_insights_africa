"""Quality checks V-1 to V-12 (docs/methodology.md, section 4.2).

Each check returns a list of problems. An empty list means the check passed.
"""
import csv
import hashlib
import io
import math
from pathlib import Path

import pandas as pd

from dia import schema

CHECKS = {
    "V-1": "SHA-256 of each raw file equals the recorded value",
    "V-2": "Each raw file has exactly the 11 expected columns",
    "V-3": "54 countries, identical to the reference table",
    "V-4": "Years 1990 to 2022, 33 distinct values",
    "V-5": "Sexes are women and men only",
    "V-6": "country_estimates has 7,128 rows",
    "V-7": "age_specific_estimates has 53,460 rows",
    "V-8": "No duplicate key",
    "V-9": "All non-missing values are between 0 and 1",
    "V-10": "Lower bound <= estimate <= upper bound",
    "V-11": "Missing values only for treatment at ages 18-29",
    "V-12": "Every processed value equals its raw value",
}


class CheckError(Exception):
    """A quality check failed. Nothing must be written."""

    def __init__(self, check, problems):
        self.check, self.problems = check, problems
        shown = "\n".join(f"  - {p}" for p in problems[:10])
        more = f"\n  ... and {len(problems) - 10} more" if len(problems) > 10 else ""
        super().__init__(f"{check} failed: {CHECKS.get(check, check)}\n{shown}{more}")


def require(check, problems):
    """Stop the pipeline if a check found problems."""
    if problems:
        raise CheckError(check, problems)


def sha256(path):
    with open(path, "rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def fingerprints(raw_dir, expected):
    """V-1. `expected` maps each file name to its recorded SHA-256."""
    problems = []
    for name, recorded in expected.items():
        path = Path(raw_dir) / name
        if not path.is_file():
            problems.append(f"{name}: file not found in {raw_dir}")
        elif (found := sha256(path)) != recorded:
            problems.append(f"{name}: expected {recorded}, found {found}")
    return problems


def raw_columns(name, found, expected):
    """V-2."""
    found, expected = list(found), list(expected)
    if found == expected:
        return []
    return [f"{name}: missing {[c for c in expected if c not in found]}, "
            f"unexpected {[c for c in found if c not in expected]} (or a different order)"]


def reference_table(ref):
    """The reference table itself must be sound before it is used as the list of countries."""
    problems = []
    if tuple(ref.columns) != schema.REFERENCE_COLUMNS:
        return [f"unexpected columns: {list(ref.columns)}"]
    if len(ref) != schema.N_COUNTRIES or ref["iso3"].duplicated().any():
        problems.append(f"expected {schema.N_COUNTRIES} distinct countries, found {len(ref)} rows, "
                        f"{ref['iso3'].nunique()} distinct")
    blank = ref.isna() | ref.apply(lambda col: col.astype(str).str.strip() == "")
    problems += [f"empty {col} for {ref.at[i, 'iso3']}" for col in ref for i in ref.index[blank[col]]]
    pairs = ref.groupby(["m49_subregion_code", "m49_subregion_key"]).size().to_dict()
    expected = {(code, key): n for code, (key, n) in schema.SUBREGIONS.items()}
    if pairs != expected:
        problems.append(f"sub-regions: expected {expected}, found {pairs}")
    return problems


def _rows(table, mask, key):
    return [" ".join(str(v) for v in row) for row in table.loc[mask, list(key)].itertuples(index=False)]


def processed_tables(country, age, ref):
    """V-3 to V-11. Returns {check: problems}."""
    out = {f"V-{n}": [] for n in range(3, 12)}
    tables = (("country_estimates", country, schema.COUNTRY_KEY), ("age_specific_estimates", age, schema.AGE_KEY))
    for name, table, key in tables:
        def compare(check, found, expected):
            if (found := set(found)) != (expected := set(expected)):
                out[check].append(f"{name}: missing {sorted(expected - found)}, unexpected {sorted(found - expected)}")

        compare("V-3", table["iso3"], ref["iso3"])
        compare("V-4", table["year"], schema.YEARS)
        compare("V-5", table["sex"], schema.SEXES)

        out["V-8"] += [f"{name}: {r}" for r in _rows(table, table.duplicated(list(key), keep=False), key)]
        for col in schema.VALUES:
            bad = table[col].notna() & ~table[col].between(0, 1)
            out["V-9"] += [f"{name}, {col}: {r}" for r in _rows(table, bad, key)]
        for mid, low, high in (schema.PREVALENCE, schema.TREATED):
            complete = table[[mid, low, high]].notna().all(axis=1)
            ordered = (table[low] <= table[mid]) & (table[mid] <= table[high])
            out["V-10"] += [f"{name}, {mid}: {r}" for r in _rows(table, complete & ~ordered, key)]
        no_treatment = (table["age_group"].isin(schema.AGE_GROUPS_WITHOUT_TREATMENT)
                        if "age_group" in table else pd.Series(False, index=table.index))
        for col in schema.VALUES:
            # Exactly these cells are missing: no gap elsewhere, and no invented value here.
            expected_missing = no_treatment if col in schema.TREATED else pd.Series(False, index=table.index)
            out["V-11"] += [f"{name}, {col}: {r}" for r in _rows(table, table[col].isna() != expected_missing, key)]

    for check, name, table, expected in (("V-6", "country_estimates", country, schema.N_COUNTRY_ROWS),
                                         ("V-7", "age_specific_estimates", age, schema.N_AGE_ROWS)):
        if len(table) != expected:
            out[check].append(f"{name}: expected {expected} rows, found {len(table)}")
    return out


def _number(text):
    return math.nan if text in ("", "NA") else float(text)


def equality_with_raw(processed_csv, raw_texts, key, countries):
    """V-12. Compare the text about to be written with the raw text, number by number.

    This deliberately does not use pandas or any function of the pipeline: a second, separate
    reading would reveal a mistake made in the first one.
    `raw_texts` is a list of (raw CSV text, function giving the last part of the key from `Age`).
    Returns (problems, number of values compared).
    """
    raw = {}
    for text, last_key in raw_texts:
        reader = csv.reader(io.StringIO(text))
        next(reader)
        for _name, iso, sex, year, age, *values in reader:
            if iso in countries:
                raw[iso, sex.lower(), year, last_key(age)] = [_number(v) for v in values]

    problems, compared = [], 0
    for row in csv.DictReader(io.StringIO(processed_csv)):
        row_key = tuple(row[k] for k in key)
        source = raw.pop(row_key, None)
        if source is None:
            problems.append(f"{' '.join(row_key)}: not in the raw file")
            continue
        for col, expected in zip(schema.VALUES, source, strict=True):
            found = _number(row[col])
            compared += 1
            if found != expected and not (math.isnan(found) and math.isnan(expected)):
                problems.append(f"{' '.join(row_key)}, {col}: raw {expected!r}, processed {found!r}")
    problems += [f"{' '.join(k)}: in the raw file but not processed" for k in raw]
    return problems, compared

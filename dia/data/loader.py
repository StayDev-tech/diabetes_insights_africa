"""Load DIA's processed tables once, with the types defined in dia/schema.py.

The app never reads the raw NCD-RisC files. If the processed files are missing or incomplete,
DataNotReady is raised and the page shows a translated message instead of an error.
"""
import json
from typing import NamedTuple

import pandas as pd
import streamlit as st

from dia import schema, settings


class DataNotReady(Exception):
    """The pipeline has not been run, or its output is not the expected one."""


class Data(NamedTuple):
    country: pd.DataFrame
    age: pd.DataFrame
    reference: pd.DataFrame
    manifest: dict


def read_table(path, columns, n_rows):
    types = {c: "float64" for c in schema.VALUES} | {"year": "int64"}
    table = pd.read_csv(path, dtype={c: types.get(c, "str") for c in columns}, na_values=[""], keep_default_na=False)
    if tuple(table.columns) != columns or len(table) != n_rows:
        raise DataNotReady(f"{path.name}: unexpected columns or number of rows")
    if "age_group" in table:
        table["age_group"] = pd.Categorical(table["age_group"], categories=schema.AGE_GROUPS, ordered=True)
    return table


def read_all(folder, reference_file):
    try:
        manifest = json.loads((folder / "build_manifest.json").read_text(encoding="utf-8"))
        failed = [name for name, check in manifest["checks"].items() if check["result"] != "pass"]
        if failed or len(manifest["checks"]) != 12:
            raise DataNotReady(f"quality checks not passed: {failed}")
        return Data(
            read_table(folder / "country_estimates.csv", schema.COUNTRY_COLUMNS, schema.N_COUNTRY_ROWS),
            read_table(folder / "age_specific_estimates.csv", schema.AGE_COLUMNS, schema.N_AGE_ROWS),
            pd.read_csv(reference_file, dtype="str", keep_default_na=False, encoding="utf-8"),
            manifest,
        )
    except (OSError, ValueError, KeyError) as error:  # missing file, damaged file, missing field
        raise DataNotReady(str(error)) from error


@st.cache_data(show_spinner=False)
def load_information():
    """The country table and the manifest only: small, so quick to read many times on one page."""
    data = load()
    return data.reference, data.manifest


@st.cache_data(show_spinner=False)
def load():
    """The tables, read from disk only once and then kept in memory."""
    return read_all(settings.PROCESSED_DIR, settings.REFERENCE_FILE)

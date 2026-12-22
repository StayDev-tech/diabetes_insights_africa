"""Build DIA's two processed tables from the three raw NCD-RisC files.

Run from the repository root:  python -m pipeline.build_processed_data

The raw files are only read. No value is changed, rounded, filled or combined.
Nothing is written unless the 12 checks pass (docs/technical_architecture.md, section 6).
"""
import io
import json
import os
import platform
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from dia import __version__, schema, settings
from pipeline import checks

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
REFERENCE_FILE = ROOT / "data" / "reference" / "countries_africa.csv"

DOWNLOAD_DATE = "2026-12-18"
STD_FILE = "NCD_RisC_Lancet_2024_Diabetes_age_standardised_countries.csv"
CRUDE_FILE = "NCD_RisC_Lancet_2024_Diabetes_crude_countries.csv"
AGE_ZIP = "NCD_RisC_Lancet_2024_Diabetes_age_specific_countries.zip"
AGE_FILE = "NCD_RisC_Lancet_2024_Diabetes_age_specific_countries.csv"  # inside the ZIP
SHA256 = {  # recorded on 18 Dec 2026, docs/data_dictionary.md, section 1.3
    STD_FILE: "08b48df3cc1fe2c74847cc329790909bbfbdeb0756e228ca3df6147950dc8e25",
    CRUDE_FILE: "7fcfe4bd3d1d64566d318707738aafbcc9aa0f40d2b1ddc62270b12fbc2bc0dd",
    AGE_ZIP: "f4a85eb82e7be2d8e3720187cd0a082677f2d3e5b2385b91f8577f83ad5b1d97",
}


def raw_column_names(prevalence_ages="", treated_ages=""):
    """The 11 raw column names. The age-specific file has no '(18+ years)' suffix."""
    names = ["Country/Region/World", "ISO", "Sex", "Year", "Age"]
    for base in (f"Prevalence of diabetes{prevalence_ages}",
                 f"Proportion of people with diabetes who were treated{treated_ages}"):
        names += [base, f"{base} lower 95% uncertainty interval", f"{base} upper 95% uncertainty interval"]
    return names


ALL_AGES_COLUMNS = raw_column_names(" (18+ years)", " (30+ years)")
AGE_SPECIFIC_COLUMNS = raw_column_names()


def read_raw_texts(raw_dir):
    """Read the raw files as text. The ZIP is read in memory and never extracted."""
    texts = {name: (raw_dir / name).read_text(encoding="utf-8") for name in (STD_FILE, CRUDE_FILE)}
    with zipfile.ZipFile(raw_dir / AGE_ZIP) as archive:
        texts[AGE_FILE] = archive.read(AGE_FILE).decode("utf-8")
    return texts


def read_table(text):
    """Only "NA" (raw files) and empty cells (processed files) mean missing.

    V-12 proves later that every number was read exactly.
    """
    return pd.read_csv(io.StringIO(text), na_values=["NA", ""], keep_default_na=False)


def read_reference(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8")


def estimate_type(age_label):
    """'Age-standardised' -> 'age_standardised', 'Crude' -> 'crude'."""
    return age_label.lower().replace("-", "_")


def prepare(raw, ref, split_name, split_codes, convert=None):
    """Keep the 54 countries, rename the columns, add the sub-region and sort."""
    table = raw[raw["ISO"].isin(ref["iso3"])].copy()
    table.columns = ["name_source", "iso3", "sex", "year", split_name, *schema.VALUES]
    table["sex"] = table["sex"].str.lower()
    if convert:
        table[split_name] = table[split_name].map(convert)
    unknown = sorted(set(table[split_name]) - set(split_codes))
    if unknown:
        raise ValueError(f"Unknown values in the raw 'Age' column: {unknown}")
    table["m49_subregion_key"] = table["iso3"].map(ref.set_index("iso3")["m49_subregion_key"])

    # Explicit order: country, women then men, year, then age group from youngest to oldest.
    order = {"sex": schema.SEXES, split_name: split_codes}
    table = table.sort_values(
        ["iso3", "sex", "year", split_name], ignore_index=True,
        key=lambda col: col.map({code: i for i, code in enumerate(order[col.name])}) if col.name in order else col)
    return table[["iso3", "m49_subregion_key", "sex", "year", split_name, *schema.VALUES]]


def to_csv(table):
    """UTF-8, comma, '.' decimal mark, empty cell when missing, full precision."""
    return table.to_csv(index=False, lineterminator="\n")


def build(raw_dir=RAW_DIR, reference_file=REFERENCE_FILE, output_dir=PROCESSED_DIR):
    """Run every step and return the manifest. Raises CheckError before writing anything."""
    raw_dir, output_dir = Path(raw_dir), Path(output_dir)
    results = {}

    checks.require("V-1", checks.fingerprints(raw_dir, SHA256))
    results["V-1"] = "pass"

    texts = read_raw_texts(raw_dir)
    raw = {name: read_table(text) for name, text in texts.items()}
    checks.require("V-2", [
        problem for name, table in raw.items() for problem in
        checks.raw_columns(name, table.columns, AGE_SPECIFIC_COLUMNS if name == AGE_FILE else ALL_AGES_COLUMNS)])
    results["V-2"] = "pass"

    ref = read_reference(reference_file)
    checks.require("Reference table", checks.reference_table(ref))

    all_ages = pd.concat([raw[STD_FILE], raw[CRUDE_FILE]], ignore_index=True)
    country = prepare(all_ages, ref, "estimate_type", schema.ESTIMATE_TYPES, estimate_type)
    age = prepare(raw[AGE_FILE], ref, "age_group", schema.AGE_GROUPS)

    for check, problems in checks.processed_tables(country, age, ref).items():
        checks.require(check, problems)
        results[check] = "pass"

    # V-12 looks at the final text, so it also covers the conversion to CSV.
    outputs = {"country_estimates.csv": to_csv(country), "age_specific_estimates.csv": to_csv(age)}
    countries = set(ref["iso3"])
    bad_country, n_country = checks.equality_with_raw(
        outputs["country_estimates.csv"], [(texts[STD_FILE], estimate_type), (texts[CRUDE_FILE], estimate_type)],
        schema.COUNTRY_KEY, countries)
    bad_age, n_age = checks.equality_with_raw(
        outputs["age_specific_estimates.csv"], [(texts[AGE_FILE], str)], schema.AGE_KEY, countries)
    checks.require("V-12", bad_country + bad_age)
    results["V-12"] = "pass"

    manifest = {
        "attribution": settings.NCD_RISC_ATTRIBUTION,
        "terms_of_use": settings.NCD_RISC_TERMS,
        "dia_version": __version__,
        "built_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python_version": platform.python_version(),
        "pandas_version": pd.__version__,
        "raw_files": [{"name": name, "size_bytes": (raw_dir / name).stat().st_size, "sha256": digest,
                       "download_date": DOWNLOAD_DATE} for name, digest in SHA256.items()],
        "processed_files": {"country_estimates.csv": {"rows": len(country)},
                            "age_specific_estimates.csv": {"rows": len(age)}},
        "values_compared_with_raw": n_country + n_age,
        "checks": {check: {"description": text, "result": results[check]} for check, text in checks.CHECKS.items()},
    }
    outputs["build_manifest.json"] = json.dumps(manifest, indent=2) + "\n"
    write_all(outputs, output_dir)
    return manifest


def write_all(outputs, output_dir):
    """Write every file under a temporary name first, so a crash cannot leave half a file."""
    output_dir.mkdir(parents=True, exist_ok=True)
    for name, text in outputs.items():
        (output_dir / f"{name}.tmp").write_bytes(text.encode("utf-8"))
    for name in outputs:
        os.replace(output_dir / f"{name}.tmp", output_dir / name)


def main():
    try:
        manifest = build()
    except checks.CheckError as error:
        print(f"STOPPED: nothing was written.\n{error}", file=sys.stderr)
        return 1
    for check, result in manifest["checks"].items():
        print(f"{check:5} {result['result']:5} {result['description']}")
    print(f"\n{manifest['values_compared_with_raw']:,} values compared with the raw files, 0 difference.")
    for name, info in manifest["processed_files"].items():
        print(f"{info['rows']:>7,} rows  data/processed/{name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

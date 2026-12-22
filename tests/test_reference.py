"""The country reference table (acceptance criterion AC-DATA-18)."""
import csv
import io

from dia import schema
from pipeline import build_processed_data as pipeline
from pipeline import checks


def test_schema_sizes_match_the_documents():
    assert (schema.N_COUNTRY_ROWS, schema.N_AGE_ROWS) == (7128, 53460)
    assert sum(n for _, n in schema.SUBREGIONS.values()) == schema.N_COUNTRIES


def test_reference_table_is_valid(reference):
    assert checks.reference_table(reference) == []


def test_wrong_subregion_and_empty_name_are_detected(reference):
    moved = reference.copy()
    moved.loc[moved["iso3"] == "SDN", ["m49_subregion_code", "m49_subregion_key"]] = ["014", "eastern_africa"]
    assert checks.reference_table(moved)
    empty = reference.copy()
    empty.loc[0, "name_fr"] = " "
    assert checks.reference_table(empty)


def test_names_are_unambiguous_and_unspoiled(reference):
    for column in (c for c in reference if c.startswith("name_")):
        assert reference[column].is_unique, column
        assert (reference[column] == reference[column].str.strip()).all(), column
    names = reference.set_index("iso3")
    assert names.loc["COG", "name_short_fr"] == "Congo" and names.loc["COD", "name_short_fr"] == "RD Congo"
    assert names.loc["NAM", "name_en"] == "Namibia"  # ISO2 "NA" must never be read as missing


def test_source_names_match_the_raw_files(built, reference):
    expected = dict(zip(reference["iso3"], reference["name_source"], strict=True))
    for name, text in pipeline.read_raw_texts(pipeline.RAW_DIR).items():
        found = {row[1]: row[0] for row in csv.reader(io.StringIO(text)) if row[1] in expected}
        assert found == expected, name

"""The pipeline on the real files (acceptance criteria AC-DATA-01 to AC-DATA-13)."""
import csv
import json
import shutil
from pathlib import Path

import pytest

from dia import schema, settings
from pipeline import build_processed_data as pipeline
from pipeline import checks


def test_all_checks_pass_and_manifest_is_complete(built):
    folder, manifest, _ = built
    assert manifest == json.loads((folder / "build_manifest.json").read_text(encoding="utf-8"))
    assert list(manifest["checks"]) == [f"V-{n}" for n in range(1, 13)]
    assert all(c["result"] == "pass" for c in manifest["checks"].values())
    assert {f["sha256"] for f in manifest["raw_files"]} == set(pipeline.SHA256.values())
    assert all(f["size_bytes"] > 0 and f["download_date"] == "2026-12-18" for f in manifest["raw_files"])
    for field in ("dia_version", "built_at_utc", "python_version", "pandas_version"):
        assert manifest[field]
    assert manifest["values_compared_with_raw"] == (7128 + 53460) * 6


def test_ncd_risc_attribution_is_exact_everywhere(built):
    """Condition of NCD-RisC's permission: this exact text, and non-commercial use only."""
    required = ("The estimates presented here are sourced from the NCD Risk Factor Collaboration (NCD-RisC) and are "
                "publicly available at ncdrisc.org. The data should be interpreted in accordance with the methods and "
                "limitations described in the relevant NCD-RisC publication(s).")
    assert settings.NCD_RISC_ATTRIBUTION == required
    assert (built[1]["attribution"], built[1]["terms_of_use"]) == (required, "Academic, non-commercial use only.")
    for name in ("README.md", "data/README.md"):
        text = (Path(pipeline.ROOT) / name).read_text(encoding="utf-8")
        assert required in text and "non-commercial use only" in text, name


def test_written_files_have_the_expected_structure(built):
    folder = built[0]
    assert sorted(p.name for p in folder.iterdir()) == [
        "age_specific_estimates.csv", "build_manifest.json", "country_estimates.csv"]
    for name, columns, rows in (("country_estimates.csv", schema.COUNTRY_COLUMNS, 7128),
                                ("age_specific_estimates.csv", schema.AGE_COLUMNS, 53460)):
        content = (folder / name).read_bytes()
        assert not content.startswith(b"\xef\xbb\xbf") and b"\r" not in content
        lines = list(csv.reader(content.decode("utf-8").splitlines()))
        assert tuple(lines[0]) == columns
        assert len(lines) - 1 == rows


def test_known_values_checked_by_hand_against_the_raw_file(built):
    """Cameroon, women, 2022, age-standardised: digits copied from the raw file."""
    raw_line = next(line for line in (pipeline.RAW_DIR / pipeline.STD_FILE).read_text(encoding="utf-8").splitlines()
                    if '"CMR"' in line and '"Women"' in line and ",2022," in line)
    raw_values = raw_line.split(",")[5:]
    with open(built[0] / "country_estimates.csv", encoding="utf-8", newline="") as file:
        row = next(r for r in csv.DictReader(file) if (r["iso3"], r["sex"], r["year"], r["estimate_type"])
                   == ("CMR", "women", "2022", "age_standardised"))
    assert [float(row[c]) for c in schema.VALUES] == [float(v) for v in raw_values]
    assert row["m49_subregion_key"] == "middle_africa"


def test_age_groups_are_in_order(tables):
    first = tables[1].head(15)
    assert tuple(first["age_group"]) == schema.AGE_GROUPS
    assert first["treated"].isna().tolist() == [True] * 3 + [False] * 12


def test_two_runs_give_identical_files(built, tmp_path):
    pipeline.build(output_dir=tmp_path)
    for name in ("country_estimates.csv", "age_specific_estimates.csv"):
        assert (tmp_path / name).read_bytes() == (built[0] / name).read_bytes()


def test_raw_files_are_untouched(built):
    before = built[2]
    assert {p.name for p in pipeline.RAW_DIR.iterdir()} - {".gitkeep"} == set(pipeline.SHA256)
    assert {name: (pipeline.RAW_DIR / name).stat().st_mtime_ns for name in before} == before
    assert checks.fingerprints(pipeline.RAW_DIR, pipeline.SHA256) == []


@pytest.mark.parametrize("problem", ["altered", "missing"])
def test_modified_input_is_refused_and_nothing_is_written(built, tmp_path, problem):
    raw_copy, output = tmp_path / "raw_copy", tmp_path / "output"
    raw_copy.mkdir()
    for name in pipeline.SHA256:
        shutil.copy(pipeline.RAW_DIR / name, raw_copy / name)
    target = raw_copy / pipeline.CRUDE_FILE
    if problem == "altered":
        target.write_bytes(target.read_bytes().replace(b"2022", b"2023", 1))
    else:
        target.unlink()
    with pytest.raises(checks.CheckError, match="V-1") as error:
        pipeline.build(raw_dir=raw_copy, output_dir=output)
    assert pipeline.CRUDE_FILE in str(error.value)
    assert not output.exists()


def test_failure_in_a_late_check_writes_nothing(built, tmp_path, monkeypatch):
    """A rounding error in the CSV must be caught by V-12, before any file is written."""
    exact = pipeline.to_csv
    monkeypatch.setattr(pipeline, "to_csv", lambda table: exact(table.round(6)))
    with pytest.raises(checks.CheckError, match="V-12"):
        pipeline.build(output_dir=tmp_path / "output")
    assert not (tmp_path / "output").exists()

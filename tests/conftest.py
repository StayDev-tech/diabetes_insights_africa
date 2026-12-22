"""Shared test data. The real raw files are only read; every output goes to a temporary folder."""
import pytest

from pipeline import build_processed_data as pipeline


@pytest.fixture(scope="session")
def built(tmp_path_factory):
    """Run the real pipeline once, in a temporary folder."""
    if not all((pipeline.RAW_DIR / name).is_file() for name in pipeline.SHA256):
        pytest.skip("The NCD-RisC files are not in data/raw/ (they are never published with DIA).")
    before = {name: (pipeline.RAW_DIR / name).stat().st_mtime_ns for name in pipeline.SHA256}
    folder = tmp_path_factory.mktemp("processed")
    manifest = pipeline.build(output_dir=folder)
    return folder, manifest, before


@pytest.fixture(scope="session")
def reference():
    return pipeline.read_reference(pipeline.REFERENCE_FILE)


@pytest.fixture(scope="session")
def tables(built):
    folder = built[0]
    return (pipeline.read_table((folder / "country_estimates.csv").read_text(encoding="utf-8")).copy(),
            pipeline.read_table((folder / "age_specific_estimates.csv").read_text(encoding="utf-8")).copy())

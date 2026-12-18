
from pathlib import Path

from retail_assistant.core.paths import (
    PROJECT_ROOT,
    DATA_DIR,
    RAW_DATA_DIR,
    OUTPUTS_DIR,
)


def test_project_root_exists():
    assert PROJECT_ROOT.exists()
    assert PROJECT_ROOT.is_dir()


def test_data_directory_path():
    assert DATA_DIR == PROJECT_ROOT / "data"


def test_raw_data_directory_path():
    assert RAW_DATA_DIR == DATA_DIR / "raw"


def test_outputs_directory_path():
    assert OUTPUTS_DIR == PROJECT_ROOT / "outputs"

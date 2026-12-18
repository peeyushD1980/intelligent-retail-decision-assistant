from pathlib import Path


# Project root directory
# paths.py is located at:
# project_root/src/retail_assistant/core/paths.py
PROJECT_ROOT = Path(__file__).resolve().parents[3]


# Main directories
SRC_DIR = PROJECT_ROOT / "src"
DATA_DIR = PROJECT_ROOT / "data"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"


# Data directories
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
POLICIES_DIR = DATA_DIR / "policies"


# Output directories
MODELS_DIR = OUTPUTS_DIR / "models"
LOGS_DIR = OUTPUTS_DIR / "logs"
VECTOR_STORES_DIR = OUTPUTS_DIR / "vector_stores"


# Existing project files
RAW_RETAIL_DATA = RAW_DATA_DIR / "retail_interactions.csv"
PROCESSED_RETAIL_DATA = PROCESSED_DATA_DIR / "retail_processed.csv"
RETAIL_POLICIES_FILE = POLICIES_DIR / "retail_policies.json"


def ensure_runtime_directories() -> None:
    """
    Create directories required at runtime if they do not exist.

    This function is explicit: importing paths.py will not
    automatically create directories.
    """
    directories = [
        PROCESSED_DATA_DIR,
        MODELS_DIR,
        LOGS_DIR,
        VECTOR_STORES_DIR,
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)

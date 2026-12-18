
import logging
from retail_assistant.core.config import settings
from retail_assistant.core.paths import LOGS_DIR


def setup_logging() -> None:
    """
    Configure centralized application logging.

    Logs are written to both the console and a log file.
    """

    # Create log directory if it does not exist
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    # Determine logging level
    log_level = logging.DEBUG if settings.DEBUG else logging.INFO

    # Define common log format
    log_format = (
        "%(asctime)s | %(levelname)s | "
        "%(name)s | %(message)s"
    )

    formatter = logging.Formatter(log_format)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # File handler
    file_handler = logging.FileHandler(
        LOGS_DIR / "retail_assistant.log",
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)

    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)

    # Avoid duplicate handlers if setup_logging is called again
    if not root_logger.handlers:
        root_logger.addHandler(console_handler)
        root_logger.addHandler(file_handler)


def get_logger(name: str) -> logging.Logger:
    """
    Return a logger for the calling module.
    """
    return logging.getLogger(name)

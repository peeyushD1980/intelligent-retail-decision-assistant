import os
from dataclasses import dataclass
from dotenv import load_dotenv
from retail_assistant.core.paths import PROJECT_ROOT


# Load environment variables from project-root/.env
load_dotenv(PROJECT_ROOT / ".env")


def get_bool_env(name: str, default: bool = False) -> bool:
    """Read a boolean environment variable."""
    value = os.getenv(name)

    if value is None:
        return default

    return value.strip().lower() in ("true", "1", "yes", "y")


@dataclass(frozen=True)
class Settings:
    """Central application configuration."""

    # Application settings
    APP_NAME: str = "Intelligent Retail Decision Assistant"
    APP_ENV: str = os.getenv("APP_ENV", "development")
    DEBUG: bool = get_bool_env("DEBUG", True)

    # OpenAI settings
    OPENAI_API_KEY: str | None = os.getenv("OPENAI_API_KEY")
    OPENAI_BASE_URL: str | None = os.getenv("OPENAI_BASE_URL")

    # LLM settings
    LLM_MODEL: str = os.getenv("LLM_MODEL", "gpt-4o-mini")
    EMBEDDING_MODEL: str = os.getenv(
        "EMBEDDING_MODEL",
        "text-embedding-3-small",
    )


# Create a single application settings instance
settings = Settings()


def require_openai_api_key() -> str:
    """
    Return the OpenAI API key or raise a clear error
    when an OpenAI-dependent operation is requested.
    """
    if not settings.OPENAI_API_KEY:
        raise RuntimeError(
            "OPENAI_API_KEY is missing. "
            "Please configure it in your project-root .env file."
        )

    return settings.OPENAI_API_KEY

def require_openai_base_url() -> str:
    """
    Return the OpenAI BASE URL or raise a clear error
    when an OpenAI-dependent operation is requested.
    """
    if not settings.OPENAI_BASE_URL:
        raise RuntimeError(
            "OPENAI_BASE_URL is missing. "
            "Please configure it in your project-root .env file."
        )

    return settings.OPENAI_BASE_URL

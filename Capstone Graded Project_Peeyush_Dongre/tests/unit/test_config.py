
import pytest
from types import SimpleNamespace
from retail_assistant.core.config import (
    settings,
    require_openai_api_key,
    require_openai_base_url,
)


def test_application_name():
    assert settings.APP_NAME == "Intelligent Retail Decision Assistant"


def test_default_llm_model():
    assert settings.LLM_MODEL == "gpt-4o-mini"


def test_default_embedding_model():
    assert settings.EMBEDDING_MODEL == "text-embedding-3-small"


def test_require_openai_api_key(monkeypatch):
    test_settings = SimpleNamespace(
        OPENAI_API_KEY="test-api-key"
    )

    monkeypatch.setattr(
        "retail_assistant.core.config.settings",
        test_settings,
    )

    assert require_openai_api_key() == "test-api-key"



def test_missing_openai_api_key(monkeypatch):
    test_settings = SimpleNamespace(
        OPENAI_API_KEY=None
    )

    monkeypatch.setattr(
        "retail_assistant.core.config.settings",
        test_settings,
    )

    with pytest.raises(RuntimeError, match="OPENAI_API_KEY is missing"):
        require_openai_api_key()


def test_require_openai_base_url(monkeypatch):
    test_settings = SimpleNamespace(
        OPENAI_BASE_URL="https://example.com/v1"
    )

    monkeypatch.setattr(
        "retail_assistant.core.config.settings",
        test_settings,
    )

    assert require_openai_base_url() == "https://example.com/v1"


def test_missing_openai_base_url(monkeypatch):
    test_settings = SimpleNamespace(
        OPENAI_BASE_URL=None
    )

    monkeypatch.setattr(
        "retail_assistant.core.config.settings",
        test_settings,
    )

    with pytest.raises(RuntimeError, match="OPENAI_BASE_URL is missing"):
        require_openai_base_url()

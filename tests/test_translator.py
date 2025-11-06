"""Unit tests for TranslationService."""

import pytest
from app.services.translator import TranslationService
from app.utils.exceptions import (
    UnsupportedLanguagePairError,
    TranslationServiceError,
    ModelLoadError
)


@pytest.fixture
def translation_service():
    """Create a translation service instance for testing."""
    return TranslationService()


def test_translation_service_init(translation_service):
    """Test TranslationService initialization."""
    assert translation_service is not None
    assert len(translation_service.models) == 2
    assert len(translation_service.tokenizers) == 2
    assert translation_service.device in ["cpu", "cuda"]


def test_translation_service_models_loaded(translation_service):
    """Test that models are loaded correctly."""
    assert ("he", "ru") in translation_service.models
    assert ("en", "he") in translation_service.models
    assert ("he", "ru") in translation_service.tokenizers
    assert ("en", "he") in translation_service.tokenizers


def test_translate_hebrew_to_russian(translation_service):
    """Test translation from Hebrew to Russian."""
    text = "שלום"
    result = translation_service.translate(text, "he", "ru")
    assert isinstance(result, str)
    assert len(result) > 0


def test_translate_english_to_hebrew(translation_service):
    """Test translation from English to Hebrew."""
    text = "Hello"
    result = translation_service.translate(text, "en", "he")
    assert isinstance(result, str)
    assert len(result) > 0


def test_translate_unsupported_pair(translation_service):
    """Test that unsupported language pairs raise UnsupportedLanguagePairError."""
    with pytest.raises(UnsupportedLanguagePairError):
        translation_service.translate("Hello", "en", "ru")


def test_translate_empty_text(translation_service):
    """Test that empty text raises ValueError."""
    with pytest.raises(ValueError, match="cannot be empty"):
        translation_service.translate("", "en", "he")


def test_translate_whitespace_only_text(translation_service):
    """Test that whitespace-only text raises ValueError."""
    with pytest.raises(ValueError, match="cannot be empty"):
        translation_service.translate("   \n\t  ", "en", "he")


def test_translate_text_too_long(translation_service):
    """Test that text exceeding max length raises ValueError."""
    long_text = "a" * 1001
    with pytest.raises(ValueError, match="too long"):
        translation_service.translate(long_text, "en", "he")


def test_translate_case_insensitive_lang_codes(translation_service):
    """Test that language codes are case insensitive."""
    text = "שלום"
    result1 = translation_service.translate(text, "HE", "RU")
    result2 = translation_service.translate(text, "he", "ru")
    assert result1 == result2


def test_translate_max_length_boundary(translation_service):
    """Test translation at maximum length boundary."""
    max_text = "a" * 1000
    result = translation_service.translate(max_text, "en", "he")
    assert isinstance(result, str)


def test_translate_min_length_boundary(translation_service):
    """Test translation at minimum length boundary."""
    result = translation_service.translate("a", "en", "he")
    assert isinstance(result, str)
    assert len(result) > 0


def test_translate_special_characters(translation_service):
    """Test translation with special characters."""
    text = "Hello! @#$%^&*()"
    result = translation_service.translate(text, "en", "he")
    assert isinstance(result, str)


def test_translate_multiline_text(translation_service):
    """Test translation with multiline text."""
    text = "Hello\nWorld\nTest"
    result = translation_service.translate(text, "en", "he")
    assert isinstance(result, str)


def test_translate_unicode_characters(translation_service):
    """Test translation with unicode characters."""
    text = "Hello 🌍 World"
    result = translation_service.translate(text, "en", "he")
    assert isinstance(result, str)


def test_model_map_structure(translation_service):
    """Test that MODEL_MAP has correct structure."""
    assert isinstance(translation_service.MODEL_MAP, dict)
    assert len(translation_service.MODEL_MAP) == 2
    assert ("he", "ru") in translation_service.MODEL_MAP
    assert ("en", "he") in translation_service.MODEL_MAP


def test_device_detection(translation_service):
    """Test that device is correctly detected."""
    assert translation_service.device in ["cpu", "cuda"]


def test_translate_normalizes_lang_codes(translation_service):
    """Test that language codes are normalized to lowercase."""
    text = "Hello"
    # Should work with mixed case
    result = translation_service.translate(text, "En", "He")
    assert isinstance(result, str)


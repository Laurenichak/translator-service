"""API endpoint tests."""

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_endpoint():
    """Test root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health_endpoint():
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data


def test_translate_hebrew_to_russian():
    """Test translation endpoint for Hebrew to Russian."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "שלום",
            "source_lang": "he",
            "target_lang": "ru"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "translated_text" in data
    assert data["source_lang"] == "he"
    assert data["target_lang"] == "ru"


def test_translate_english_to_hebrew():
    """Test translation endpoint for English to Hebrew."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "Hello",
            "source_lang": "en",
            "target_lang": "he"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "translated_text" in data
    assert data["source_lang"] == "en"
    assert data["target_lang"] == "he"


def test_translate_unsupported_pair():
    """Test translation endpoint with unsupported language pair."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "Hello",
            "source_lang": "en",
            "target_lang": "ru"
        }
    )
    assert response.status_code == 400


def test_translate_empty_text():
    """Test translation endpoint with empty text."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "",
            "source_lang": "en",
            "target_lang": "he"
        }
    )
    assert response.status_code == 422  # Validation error


def test_translate_missing_fields():
    """Test translation endpoint with missing required fields."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "Hello"
        }
    )
    assert response.status_code == 422


def test_translate_text_too_long():
    """Test with text exceeding 1000 characters."""
    long_text = "a" * 1001
    response = client.post(
        "/api/v1/translate",
        json={
            "text": long_text,
            "source_lang": "en",
            "target_lang": "he"
        }
    )
    assert response.status_code == 422  # Validation error


def test_translate_whitespace_only():
    """Test with text containing only whitespace."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "   \n\t  ",
            "source_lang": "en",
            "target_lang": "he"
        }
    )
    assert response.status_code == 400  # Business logic validation error


def test_translate_special_characters():
    """Test with special characters in text."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "Hello! @#$%^&*()",
            "source_lang": "en",
            "target_lang": "he"
        }
    )
    # Should work with special characters
    assert response.status_code == 200
    assert "translated_text" in response.json()


def test_translate_invalid_lang_code_too_short():
    """Test with language code too short."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "Hello",
            "source_lang": "e",  # Too short
            "target_lang": "he"
        }
    )
    assert response.status_code == 422  # Validation error



def test_translate_invalid_lang_code_too_long():
    """Test with language code too long."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "Hello",
            "source_lang": "english",  # Too long
            "target_lang": "he"
        }
    )
    assert response.status_code == 422  # Validation error


def test_translate_case_insensitive_lang_codes():
    """Test that language codes are case insensitive."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "Hello",
            "source_lang": "EN",  # Uppercase
            "target_lang": "HE"   # Uppercase
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "translated_text" in data
    # Language codes should be normalized to lowercase in response
    assert data["source_lang"] == "en"  # Should be normalized
    assert data["target_lang"] == "he"  # Should be normalized


def test_health_check_with_models():
    """Test health check returns correct model info."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert "models_loaded" in data
    assert "device" in data
    assert data["status"] == "healthy"
    assert data["models_loaded"] == 2  # Should have 2 models loaded


def test_health_check_models_loaded():
    """Test health check verifies models are loaded."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["models_loaded"] > 0
    assert data["device"] in ["cpu", "cuda"]


def test_translate_error_message_format():
    """Test error messages are properly formatted."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "Hello",
            "source_lang": "en",
            "target_lang": "ru"  # Unsupported pair
        }
    )
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    assert "not supported" in data["detail"].lower() or "unsupported" in data["detail"].lower()


def test_translate_max_length_boundary():
    """Test with text at maximum length (1000 characters)."""
    max_text = "a" * 1000
    response = client.post(
        "/api/v1/translate",
        json={
            "text": max_text,
            "source_lang": "en",
            "target_lang": "he"
        }
    )
    # Should work at boundary
    assert response.status_code == 200


def test_translate_min_length_boundary():
    """Test with text at minimum length (1 character)."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "a",
            "source_lang": "en",
            "target_lang": "he"
        }
    )
    # Should work at boundary
    assert response.status_code == 200


def test_translate_response_structure():
    """Test that response has correct structure."""
    response = client.post(
        "/api/v1/translate",
        json={
            "text": "Hello",
            "source_lang": "en",
            "target_lang": "he"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "translated_text" in data
    assert "source_lang" in data
    assert "target_lang" in data
    assert isinstance(data["translated_text"], str)
    assert isinstance(data["source_lang"], str)
    assert isinstance(data["target_lang"], str)


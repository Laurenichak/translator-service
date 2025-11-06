"""API routes for translation endpoints."""

import logging
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.translator import TranslationService
from app.utils.exceptions import (
    UnsupportedLanguagePairError,
    TranslationServiceError
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1", tags=["translation"])

translation_service = TranslationService()


class TranslationRequest(BaseModel):
    """Request model for translation."""
    text: str = Field(..., min_length=1, max_length=1000, description="Text to translate")
    source_lang: str = Field(..., min_length=2, max_length=5, description="Source language code")
    target_lang: str = Field(..., min_length=2, max_length=5, description="Target language code")


class TranslationResponse(BaseModel):
    """Response model for translation."""
    translated_text: str
    source_lang: str
    target_lang: str


@router.post("/translate", response_model=TranslationResponse)
async def translate(request: TranslationRequest):
    """
    Translate text from source language to target language.
    
    Supported language pairs:
    - Hebrew to Russian (he-ru)
    - English to Hebrew (en-he)
    
    Args:
        request: Translation request containing text, source_lang, and target_lang
        
    Returns:
        TranslationResponse with translated text and normalized language codes
        
    Raises:
        HTTPException: 400 for unsupported language pairs or invalid input,
                      500 for translation service errors
    """
    try:
        # Normalize language codes for consistency
        source_lang = request.source_lang.lower()
        target_lang = request.target_lang.lower()
        
        translated_text = translation_service.translate(
            text=request.text,
            source_lang=source_lang,
            target_lang=target_lang
        )
        
        logger.info(f"Translation successful: {source_lang} -> {target_lang}")
        
        return TranslationResponse(
            translated_text=translated_text,
            source_lang=source_lang,
            target_lang=target_lang
        )
    except UnsupportedLanguagePairError as e:
        logger.warning(f"Unsupported language pair: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except ValueError as e:
        logger.warning(f"Invalid input: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except TranslationServiceError as e:
        logger.error(f"Translation service error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Translation failed")


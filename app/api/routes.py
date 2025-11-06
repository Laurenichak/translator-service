"""API routes for translation endpoints."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.translator import TranslationService

router = APIRouter(prefix="/api/v1", tags=["translation"])

translation_service = TranslationService()


class TranslationRequest(BaseModel):
    """Request model for translation."""
    text: str
    source_lang: str
    target_lang: str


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
    """
    try:
        translated_text = translation_service.translate(
            text=request.text,
            source_lang=request.source_lang,
            target_lang=request.target_lang
        )
        
        return TranslationResponse(
            translated_text=translated_text,
            source_lang=request.source_lang,
            target_lang=request.target_lang
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Translation failed: {str(e)}")


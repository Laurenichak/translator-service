"""Translation service using HelsinkiNLP MarianMT models."""

import logging
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

from app.utils.exceptions import (
    ModelLoadError,
    TranslationServiceError,
    UnsupportedLanguagePairError
)

logger = logging.getLogger(__name__)


class TranslationService:
    """Service for translating text using MarianMT models."""
    
    # Model mapping for supported language pairs
    MODEL_MAP = {
        ("he", "ru"): "Helsinki-NLP/opus-mt-he-ru",
        ("en", "he"): "Helsinki-NLP/opus-mt-en-he",
    }
    
    def __init__(self):                                                          
        """Initialize the translation service and load models."""
        self.models = {}
        self.tokenizers = {}
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self._load_models()
    
    def _load_models(self):
        """Load all required translation models."""
        for (src, tgt), model_name in self.MODEL_MAP.items():
            try:
                logger.info(f"Loading model: {model_name}")
                self.tokenizers[(src, tgt)] = AutoTokenizer.from_pretrained(model_name)
                model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
                model.to(self.device)
                model.eval()
                self.models[(src, tgt)] = model
                logger.info(f"Successfully loaded model: {model_name} on {self.device}")
            except Exception as e:
                logger.error(f"Failed to load model {model_name}: {e}")
                raise ModelLoadError(f"Failed to load model {model_name}: {e}") from e
    
    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        """
        Translate text from source language to target language.
        
        Args:
            text: Text to translate
            source_lang: Source language code (e.g., 'he', 'en')
            target_lang: Target language code (e.g., 'ru', 'he')
            
        Returns:
            Translated text
            
        Raises:
            UnsupportedLanguagePairError: If language pair is not supported
            TranslationServiceError: If translation fails
        """
        # Validate input
        if not text or not text.strip():
            raise ValueError("Text cannot be empty")
        
        if len(text) > 1000:
            raise ValueError("Text is too long. Maximum length is 1000 characters")
        
        # Normalize language codes
        source_lang = source_lang.lower()
        target_lang = target_lang.lower()
        
        # Check if language pair is supported
        if (source_lang, target_lang) not in self.MODEL_MAP:
            supported_pairs = [f"{src}-{tgt}" for src, tgt in self.MODEL_MAP.keys()]
            error_msg = (
                f"Language pair {source_lang}-{target_lang} is not supported. "
                f"Supported pairs: {', '.join(supported_pairs)}"
            )
            logger.warning(error_msg)
            raise UnsupportedLanguagePairError(error_msg)
        
        # Get model and tokenizer
        model = self.models[(source_lang, target_lang)]
        tokenizer = self.tokenizers[(source_lang, target_lang)]
        
        try:
            # Tokenize input
            inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True)
            inputs = {k: v.to(self.device) for k, v in inputs.items()}
            
            # Translate
            with torch.no_grad():
                translated = model.generate(**inputs)
            
            # Decode output
            translated_text = tokenizer.decode(translated[0], skip_special_tokens=True)
            
            logger.debug(f"Translated from {source_lang} to {target_lang}: {text[:50]}...")
            return translated_text
        except Exception as e:
            logger.error(f"Translation failed: {e}", exc_info=True)
            raise TranslationServiceError(f"Translation failed: {e}") from e


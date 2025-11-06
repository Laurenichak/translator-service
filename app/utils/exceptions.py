"""Custom exceptions for the translation service."""


class TranslationError(Exception):
    """Base exception for translation errors."""
    pass


class ModelLoadError(TranslationError):
    """Raised when model loading fails."""
    pass


class UnsupportedLanguagePairError(TranslationError):
    """Raised when language pair is not supported."""
    pass


class TranslationServiceError(TranslationError):
    """Raised when translation service fails."""
    pass


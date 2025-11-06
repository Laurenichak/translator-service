"""Main application entry point for the translation service."""

from fastapi import FastAPI

from app.api import router, translation_service
from app.config import settings
from app.utils.logging_config import setup_logging

# Setup logging
setup_logging(settings.log_level)

app = FastAPI(
    title=settings.api_title,
    description=settings.api_description,
    version=settings.api_version
)

app.include_router(router)


@app.get("/")
async def root():
    """Root endpoint to check if the service is running."""
    return {"message": "Translation Service is running"}


@app.get("/health")
async def health():
    """
    Health check endpoint.
    
    Returns:
        Dictionary with health status, number of loaded models, and device information.
        Status can be "healthy" or "unhealthy".
    """
    try:
        # Check if models are loaded
        models_loaded = len(translation_service.models) > 0
        models_count = len(translation_service.models)
        
        if models_loaded:
            return {
                "status": "healthy",
                "models_loaded": models_count,
                "device": translation_service.device
            }
        else:
            return {
                "status": "unhealthy",
                "error": "Models not loaded"
            }
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e)
        }


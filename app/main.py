"""Main application entry point for the translation service."""

from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="Translation Service",
    description="REST API for translating text between Hebrew, Russian, and English",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
async def root():
    """Root endpoint to check if the service is running."""
    return {"message": "Translation Service is running"}


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


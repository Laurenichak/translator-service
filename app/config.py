"""Configuration management for the translation service."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings.
    
    Settings can be overridden via environment variables or .env file.
    Environment variable names are automatically converted (e.g., API_TITLE -> api_title).
    """
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    # API Settings
    api_title: str = "Translation Service"
    api_version: str = "1.0.0"
    api_description: str = "REST API for translating text between Hebrew, Russian, and English"
    
    # Server Settings
    host: str = "0.0.0.0"
    port: int = 8000
    
    # Logging
    log_level: str = "INFO"
    
    # Model Settings
    device: str = "auto"  # auto, cpu, cuda
    max_text_length: int = 1000


settings = Settings()


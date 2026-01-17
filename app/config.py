"""
Multi-Language Invoice Extractor using Gemini Pro
Configuration module for Gemini Vision API and database setup.
"""

import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings."""

    # Gemini Configuration
    gemini_api_key: str = os.getenv("GEMINI_API_KEY", "")

    # Database
    database_url: str = os.getenv(
        "DATABASE_URL", "sqlite:///./invoice_extractor.db"
    )

    # Application
    environment: str = os.getenv("ENVIRONMENT", "development")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

    class Config:
        """Pydantic config."""

        env_file = ".env"
        case_sensitive = False


settings = Settings()

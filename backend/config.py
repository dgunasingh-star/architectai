"""
Configuration management for ArchitectAI backend.
Loads settings from environment variables with validation.
"""
from typing import Optional
from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import field_validator


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # API Keys
    ANTHROPIC_API_KEY: str

    # Model Configuration
    MODEL_DEFAULT: str = "claude-sonnet-4-5-20250929"
    MODEL_POWERFUL: str = "claude-opus-4-5-20250929"

    # Server Configuration
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # Directory Configuration
    UPLOAD_DIR: str = "./uploads"
    OUTPUT_DIR: str = "./outputs"
    DATABASE_URL: str = "sqlite+aiosqlite:///./architectai.db"

    # CORS Configuration
    CORS_ORIGINS: list[str] = ["http://localhost:5173", "http://localhost:3000"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True

    @field_validator("ANTHROPIC_API_KEY")
    @classmethod
    def validate_api_key(cls, v: str) -> str:
        """Ensure API key is not empty."""
        if not v or v.strip() == "":
            raise ValueError("ANTHROPIC_API_KEY must be set in .env file")
        return v

    def ensure_directories(self) -> None:
        """Create upload and output directories if they don't exist."""
        Path(self.UPLOAD_DIR).mkdir(parents=True, exist_ok=True)
        Path(self.OUTPUT_DIR).mkdir(parents=True, exist_ok=True)


# Global settings instance
settings = Settings()

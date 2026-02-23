"""
Configuration settings for UVCI AI Agent
"""
from pydantic_settings import BaseSettings
from pydantic import Field
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings"""

    # API Configuration
    API_TITLE: str = "UVCI AI Academic Assistant API"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "API for UVCI academic chatbot assistant"
    API_HOST: str = Field(default="0.0.0.0", env="API_HOST")
    API_PORT: int = Field(default=8001, env="API_PORT")

    # CORS Configuration
    CORS_ORIGINS: list[str] = Field(
        default=["http://localhost:5173", "http://localhost:3000"],
        env="CORS_ORIGINS"
    )

    # Hugging Face Configuration
    HUGGINGFACE_API_KEY: Optional[str] = Field(default=None, env="HUGGINGFACE_API_KEY")

    # Groq Configuration (RECOMMENDED - Ultra Fast)
    GROQ_API_KEY: Optional[str] = Field(default=None, env="GROQ_API_KEY")

    # Model Configuration
    PRIMARY_MODEL: str = Field(
        default="llama-3.1-8b-instant",
        env="PRIMARY_MODEL"
    )
    FALLBACK_MODEL: str = Field(
        default="llama-3.1-70b-versatile",
        env="FALLBACK_MODEL"
    )
    LIGHTWEIGHT_MODEL: str = Field(
        default="mixtral-8x7b-32768",
        env="LIGHTWEIGHT_MODEL"
    )

    # Model Parameters
    MAX_NEW_TOKENS: int = Field(default=512, env="MAX_NEW_TOKENS")
    TEMPERATURE: float = Field(default=0.7, env="TEMPERATURE")
    TOP_P: float = Field(default=0.9, env="TOP_P")
    REPETITION_PENALTY: float = Field(default=1.1, env="REPETITION_PENALTY")

    # Logging
    LOG_LEVEL: str = Field(default="INFO", env="LOG_LEVEL")
    LOG_DIR: str = Field(default="Server/logs", env="LOG_DIR")

    # Data Storage
    DATA_DIR: str = Field(default="Server/data", env="DATA_DIR")
    INTERACTIONS_DIR: str = Field(
        default="Server/data/interactions",
        env="INTERACTIONS_DIR"
    )

    # System
    DEMO_MODE: bool = Field(default=False, env="DEMO_MODE")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# Global settings instance
settings = Settings()

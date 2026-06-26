"""Configuration module for AI Assistant"""

import os
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # API Keys
    openai_api_key: Optional[str] = None
    claude_api_key: Optional[str] = None

    # Model Configuration
    ai_model: str = "gpt-4"
    temperature: float = 0.7
    max_tokens: int = 2000

    # Application Settings
    debug: bool = False
    max_history: int = 50
    log_level: str = "INFO"

    # Server Configuration
    host: str = "0.0.0.0"
    port: int = 8000

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()

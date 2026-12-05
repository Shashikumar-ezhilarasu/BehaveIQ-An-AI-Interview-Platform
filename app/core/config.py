"""
Application configuration management using pydantic-settings.
Loads environment variables from .env file with safe defaults.
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    Secrets can be provided via .env file or fallback defaults.
    """
    
    # Application
    APP_NAME: str = "HR Chat Backend"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # MongoDB
    MONGODB_URI: str = "mongodb://localhost:27017/hr_chat_db"
    
    # JWT
    JWT_SECRET_KEY: str = "hr-chat-backend-super-secret-jwt-key-2026-production-ready"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    
    # Google Gemini
    GEMINI_API_KEY: str = ""
    
    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore"


# Global settings instance
settings = Settings()

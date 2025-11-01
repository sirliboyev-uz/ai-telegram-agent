"""
Configuration management for AI Telegram Bot
"""
from pydantic_settings import BaseSettings
from typing import Optional
import pytz


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # Telegram Configuration
    telegram_bot_token: str
    admin_id: int = 1545224574
    channel_id: int = -1002826984474

    # AI API Keys
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None

    # Database
    database_url: str = "sqlite:///./ai_telegram_bot.db"

    # Scheduler
    daily_post_time: str = "09:00"
    timezone: str = "Asia/Tashkent"

    # News Sources
    news_api_key: Optional[str] = None
    bing_search_key: Optional[str] = None

    # Application
    debug: bool = False
    log_level: str = "INFO"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

    @property
    def tz(self):
        """Get timezone object"""
        return pytz.timezone(self.timezone)


# Global settings instance
settings = Settings()

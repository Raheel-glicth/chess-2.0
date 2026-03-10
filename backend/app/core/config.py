from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "ChatChess API"
    environment: str = "development"
    cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:3000"])

    # Use PostgreSQL in production; SQLite keeps local setup simple.
    database_url: str = "sqlite:///./chatchess.db"

    stockfish_path: str | None = None
    stockfish_depth: int = 12
    stockfish_time_limit: float = 0.08

    weakness_model_path: str = str(Path(__file__).resolve().parents[2] / "ml" / "artifacts" / "weakness_bundle.joblib")

    openrouter_api_key: str | None = None
    openrouter_model: str = "openai/gpt-4o-mini"
    openrouter_base_url: str = "https://openrouter.ai/api/v1"


@lru_cache
def get_settings() -> Settings:
    return Settings()

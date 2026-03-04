"""Retail Brain OS — Application Configuration."""

from pathlib import Path
from pydantic_settings import BaseSettings

# Project root is one level above backend/
_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    # App
    app_name: str = "Retail Brain OS"
    environment: str = "development"
    debug: bool = True
    secret_key: str = "retail-brain-dev-secret-key-change-in-production"

    # Database
    database_url: str = "sqlite+aiosqlite:///./demo.db"
    database_url_sync: str = "sqlite:///./demo.db"
    sqlite_fallback: bool = True

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # AI
    anthropic_api_key: str = ""
    claude_model: str = "claude-sonnet-4-20250514"

    # AWS Bedrock fallback
    aws_region: str = "us-east-1"
    bedrock_model_id: str = "us.anthropic.claude-haiku-4-5-20251001-v1:0"

    # External APIs
    news_api_key: str = ""

    # Paths — default to project root data/ and models/
    data_dir: str = str(_PROJECT_ROOT / "data")
    models_dir: str = str(_PROJECT_ROOT / "models")

    @property
    def data_path(self) -> Path:
        return Path(self.data_dir)

    @property
    def models_path(self) -> Path:
        return Path(self.models_dir)

    @property
    def is_sqlite(self) -> bool:
        return "sqlite" in self.database_url

    model_config = {"env_file": str(_PROJECT_ROOT / ".env.local"), "env_file_encoding": "utf-8"}


settings = Settings()

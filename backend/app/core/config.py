import os
from typing import List
from pydantic import BaseModel


def normalize_database_url(url: str) -> str:
    """
    Chuẩn hóa DATABASE_URL cho SQLAlchemy Async:
    - Render/Heroku/Supabase thường cấp dạng `postgres://...` hoặc `postgresql://...`
      -> tự động chuyển sang `postgresql+asyncpg://...`.
    - Giữ nguyên `sqlite+aiosqlite://...` khi chạy local/test không có PostgreSQL.
    """
    if not url:
        return "sqlite+aiosqlite:///./food_app.db"
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql+asyncpg://", 1)
    if url.startswith("postgresql://") and "+asyncpg" not in url:
        return url.replace("postgresql://", "postgresql+asyncpg://", 1)
    return url


class Settings(BaseModel):
    PROJECT_NAME: str = os.getenv("PROJECT_NAME", "Voice-Assisted Food Ordering Backend")
    API_V1_STR: str = os.getenv("API_V1_STR", "/api/v1")
    DATABASE_URL: str = normalize_database_url(
        os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./food_app.db")
    )
    CORS_ORIGINS: List[str] = ["*"]
    DEFAULT_LAT: float = float(os.getenv("DEFAULT_LAT", "21.0285"))
    DEFAULT_LON: float = float(os.getenv("DEFAULT_LON", "105.8542"))
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")


settings = Settings()


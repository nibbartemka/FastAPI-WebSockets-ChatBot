from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


BASE_DIR: Path = Path(__file__).parent


class Settings(BaseSettings):
    # FastAPI settings
    DEBUG: bool = False
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # Redis settings
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_PASSWORD: str | None = None
    REDIS_DB: int = 0
    REDIS_SSL: bool = False
    REDIS_POOL_SIZE: int = 10
    REDIS_TIMEOUT: int = 5

    model_config = SettingsConfigDict(
        env_file=f"{BASE_DIR}/.env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )


settings: Settings = Settings()

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "DriftPainel"
    app_env: str = "development"
    database_url: str = "sqlite:///./driftpainel.sqlite3"
    redis_url: str = "redis://localhost:6379/0"
    celery_broker_url: str = "redis://localhost:6379/0"
    celery_result_backend: str = "redis://localhost:6379/1"
    celery_task_always_eager: bool = True
    storage_backend: str = "local"
    local_storage_root: str = Field(default="./storage")
    minio_endpoint: str = "localhost:9000"
    minio_access_key: str = "driftpainel"
    minio_secret_key: str = "driftpainel123"
    minio_bucket: str = "driftpainel"
    minio_secure: bool = False
    max_upload_size_mb: int = 100
    default_significance_level: float = 0.05
    default_drift_engine: str = "custom"
    drift_monitor_threshold: float = 40
    drift_retrain_threshold: float = 70

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @property
    def max_upload_size_bytes(self) -> int:
        return self.max_upload_size_mb * 1024 * 1024

    @property
    def storage_root_path(self) -> Path:
        return Path(self.local_storage_root).resolve()


@lru_cache
def get_settings() -> Settings:
    return Settings()

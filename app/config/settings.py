from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "bff-exemplo-python"
    backend_base_url: str = "http://localhost:9000"
    backend_timeout_seconds: float = 5.0
    log_level: str = "INFO"

    model_config = SettingsConfigDict(env_file=".env", env_prefix="BFF_")


@lru_cache
def get_settings() -> Settings:
    return Settings()

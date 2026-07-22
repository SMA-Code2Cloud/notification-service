from functools import lru_cache
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="ROBOBITES_")

    app_name: str = "robobites-notification-service"
    email_from: str = "updates@robobites.io"
    request_timeout_seconds: float = 3.0
    webhook_retries: int = 2

    @field_validator("request_timeout_seconds")
    @classmethod
    def positive_timeout(cls, value: float) -> float:
        if value <= 0:
            raise ValueError("request timeout must be positive")
        return value

@lru_cache
def get_settings() -> Settings:
    return Settings()

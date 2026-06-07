# config/settings.py

from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict
)


class Settings(BaseSettings):

    API_BASE_URL: str = (
        "http://localhost:8000"
    )

    MODEL_PATH: str = (
        "models/llama-3.gguf"
    )

    LOG_LEVEL: str = (
        "INFO"
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
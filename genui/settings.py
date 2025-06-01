from functools import cache
from typing import Self

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Uvicorn config
    HOST: str = "0.0.0.0"
    PORT: int = 5000
    RELOAD: bool = True
    WORKERS: int = 1

    # API config
    ORIGINS: list[str] = ["*"]
    CATCH_ERRORS: bool = False

    # OpenAI config
    OPENAI_KEY: str = ""

    model_config = SettingsConfigDict(
        env_file="envs/.env",
        extra="ignore",
        env_prefix="GENUI_",
    )

    @classmethod
    @cache
    def get(cls) -> Self:
        return Settings()  # type: ignore

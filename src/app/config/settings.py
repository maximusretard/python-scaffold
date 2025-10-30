from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


def find_env_path(start: Optional[Path] = None) -> Optional[Path]:
    """
    Find a .env file starting from the given directory (or current working directory)
    and walking up through parents. Returns the first match, or None if not found.
    """
    base = (start or Path.cwd()).resolve()
    for p in (base, *base.parents):
        candidate = p / ".env"
        if candidate.is_file():
            return candidate
    return None


_ENV_FILE = find_env_path()


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=_ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    ###########################################################################
    # REQUIRED APPLICATION SETTINGS
    # NOTE: Add any required `KEY: type` pairs here
    ###########################################################################
    APP_NAME: str


    ###########################################################################
    # Optional: Disable colored output in terminal
    NO_COLOR: bool = False


class CliSettings(BaseSettings):
    """
    Note: This is a separate class to be able to grab the NO_COLOR setting
    even if other required variables are missing.
    """
    model_config = SettingsConfigDict(
        env_file=_ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
    )
    NO_COLOR: bool = False


@lru_cache(maxsize=1)
def get_no_color() -> bool:
    return CliSettings().NO_COLOR


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()

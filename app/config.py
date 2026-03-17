from functools import lru_cache
from pathlib import Path
import os

import yaml
from pydantic import BaseModel, Field


class DatabaseSettings(BaseModel):
    url: str
    connect_args: dict[str, object] = Field(default_factory=dict)


class AuthSettings(BaseModel):
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int
    token_url: str
    admin_role: str
    default_user_role: str


class ApiSettings(BaseModel):
    title: str
    description: str
    version: str
    docs_url: str
    redoc_url: str
    root_message: str


class SeedUser(BaseModel):
    username: str
    password: str
    role: str


class SeedBook(BaseModel):
    title: str
    author: str
    isbn: str


class SeedSettings(BaseModel):
    users: list[SeedUser]
    books: list[SeedBook]


class TestCredentials(BaseModel):
    username: str
    password: str


class TestUser(TestCredentials):
    role: str


class TestBook(BaseModel):
    title: str
    author: str
    isbn: str


class TestSettings(BaseModel):
    database: DatabaseSettings
    register_user: TestUser
    login_user: TestUser
    invalid_login: TestCredentials
    admin_user: TestUser
    normal_user: TestUser
    book: TestBook


class Settings(BaseModel):
    database: DatabaseSettings
    auth: AuthSettings
    api: ApiSettings
    seed: SeedSettings
    tests: TestSettings


def _get_config_path() -> Path:
    configured_path = os.getenv("BOOK_MANAGER_CONFIG")
    if configured_path:
        return Path(configured_path).expanduser().resolve()
    return Path(__file__).resolve().parent.parent / "config.yml"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    config_path = _get_config_path()
    with config_path.open("r", encoding="utf-8") as config_file:
        raw_config = yaml.safe_load(config_file) or {}
    return Settings.model_validate(raw_config)


settings = get_settings()
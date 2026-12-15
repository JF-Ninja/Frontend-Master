
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="APP_", extra="ignore")

    name: str = "NBS-Pulse"
    env: str = "development"
    cors_origins: str = "*"


class MongoSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="MONGO_", extra="ignore")

    uri: str = "mongodb://mongodb:27017"
    db: str = "nbs_pulse"


class RedisSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="REDIS_", extra="ignore")

    url: str = "redis://redis:6379/0"
    analytics_ttl_seconds: int = 300
    session_ttl_seconds: int = 28800


class JwtSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="JWT_", extra="ignore")

    secret: str = "nbs-pulse-dev-secret-change-in-production"
    algorithm: str = "HS256"
    expire_minutes: int = 480


class Settings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore")

    app: AppSettings = AppSettings()
    mongo: MongoSettings = MongoSettings()
    redis: RedisSettings = RedisSettings()
    jwt: JwtSettings = JwtSettings()


@lru_cache
def get_settings() -> Settings:
    return Settings()

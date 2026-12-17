"""Configuration: every setting lives in one place, read from .env."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/semantic_search"
    embedding_model: str = "all-MiniLM-L6-v2"
    embedding_dim: int = 384  # must match the model's output size

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

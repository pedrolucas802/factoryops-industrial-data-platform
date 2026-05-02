from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    environment: str = "local"
    project_name: str = "factoryops"

    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "factoryops"
    postgres_user: str = "factoryops"
    postgres_password: str = "factoryops"

    minio_endpoint: str = "http://localhost:9000"
    minio_access_key: str = "minioadmin"
    minio_secret_key: str = "minioadmin"
    minio_region: str = "us-east-1"

    raw_bucket: str = "factoryops-raw"
    bronze_bucket: str = "factoryops-bronze"
    silver_bucket: str = "factoryops-silver"
    gold_bucket: str = "factoryops-gold"

    dynamodb_endpoint: str = "http://localhost:8000"
    dynamodb_region: str = "us-east-1"

    dashboard_port: int = 8501

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    @property
    def postgres_url(self) -> str:
        return (
            f"postgresql+psycopg2://{self.postgres_user}:"
            f"{self.postgres_password}@{self.postgres_host}:"
            f"{self.postgres_port}/{self.postgres_db}"
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()

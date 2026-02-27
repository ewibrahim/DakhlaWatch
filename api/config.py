"""DakhlaWatch configuration via environment variables."""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with sensible defaults for local development."""

    # App
    app_name: str = "DakhlaWatch"
    debug: bool = False

    # Copernicus Sentinel-2 (greenhouse detection + NDVI)
    copernicus_client_id: str = ""
    copernicus_client_secret: str = ""

    # Open-Meteo (free, no key needed)
    openmeteo_base_url: str = "https://api.open-meteo.com/v1"

    # Database (SQLite by default)
    database_url: str = "sqlite:///data/dakhlawatch.db"

    # Dakhla region center coordinates
    dakhla_lat: float = 23.72
    dakhla_lon: float = -15.93

    # CORS
    cors_origins: list[str] = ["http://localhost:3000", "http://localhost:8000"]

    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()

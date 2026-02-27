"""Open-Meteo weather service for Dakhla region.

Provides:
- Current weather + 7-day forecast
- Historical ERA5 data (1950-present)
- ET0 (FAO-56 reference evapotranspiration)

All free, no API key required.
"""

from __future__ import annotations

import logging
from datetime import date

import httpx

from api.config import settings

logger = logging.getLogger(__name__)

# Dakhla region center
DAKHLA_LAT = settings.dakhla_lat
DAKHLA_LON = settings.dakhla_lon

FORECAST_URL = f"{settings.openmeteo_base_url}/forecast"
ARCHIVE_URL = "https://archive-api.open-meteo.com/v1/archive"


async def get_current_and_forecast() -> dict:
    """Fetch current weather + 7-day forecast for Dakhla."""
    params = {
        "latitude": DAKHLA_LAT,
        "longitude": DAKHLA_LON,
        "current": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,et0_fao_evapotranspiration",
        "timezone": "Africa/Casablanca",
        "forecast_days": 7,
    }
    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.get(FORECAST_URL, params=params)
        resp.raise_for_status()
        return resp.json()


async def get_et0_today() -> float:
    """Get today's reference evapotranspiration (mm/day)."""
    data = await get_current_and_forecast()
    daily = data.get("daily", {})
    et0_values = daily.get("et0_fao_evapotranspiration", [])
    return et0_values[0] if et0_values else 0.0


async def get_historical(start_date: date, end_date: date) -> dict:
    """Fetch historical ERA5 data for a date range."""
    params = {
        "latitude": DAKHLA_LAT,
        "longitude": DAKHLA_LON,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "daily": "precipitation_sum,temperature_2m_max,temperature_2m_min,temperature_2m_mean,et0_fao_evapotranspiration",
        "timezone": "Africa/Casablanca",
    }
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(ARCHIVE_URL, params=params)
        resp.raise_for_status()
        return resp.json()

"""Weather endpoints for Dakhla region.

Open-Meteo provides free weather data:
- Current conditions + 7-day forecast
- Historical ERA5 reanalysis
- ET0 (FAO-56 reference evapotranspiration) — critical for water budget
"""

from __future__ import annotations

from fastapi import APIRouter

router = APIRouter()


@router.get("/current")
async def get_current_weather():
    """Current weather + 7-day forecast for Dakhla."""
    return {"location": "Dakhla", "current": {}, "forecast": []}


@router.get("/et0")
async def get_et0():
    """Current reference evapotranspiration (ET0) for water budget calculation."""
    return {"et0_mm_day": 0, "source": "Open-Meteo FAO-56"}

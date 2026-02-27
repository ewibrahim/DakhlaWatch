"""Satellite monitoring endpoints.

Uses Sentinel-2 to:
1. Detect greenhouse structures (white rectangles on sand)
2. Track NDVI health inside greenhouses
3. Detect unauthorized new greenhouse construction
"""

from __future__ import annotations

from fastapi import APIRouter

router = APIRouter()


@router.get("/greenhouses")
async def detect_greenhouses():
    """Detect greenhouse structures from latest Sentinel-2 imagery."""
    return {"greenhouses": [], "total_area_ha": 0}


@router.get("/ndvi/{farm_id}")
async def get_farm_ndvi(farm_id: str, months: int = 6):
    """NDVI time series for a specific farm."""
    return {"farm_id": farm_id, "readings": []}


@router.get("/expansion")
async def detect_expansion():
    """Detect new greenhouse construction since last scan."""
    return {"new_structures": [], "alert_count": 0}

"""Farm registry endpoints.

Each greenhouse exploitation in Dakhla is registered with:
- Location (GPS polygon or point)
- Surface area (hectares)
- Crop type (tomato, melon, blueberry, etc.)
- Water quota (m3/year based on surface and crop)
- Owner / operator info
"""

from __future__ import annotations

from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def list_farms():
    """List all registered greenhouse exploitations."""
    # TODO: load from database
    return {"farms": [], "total": 0}


@router.get("/{farm_id}")
async def get_farm(farm_id: str):
    """Get details for a specific farm."""
    return {"farm_id": farm_id, "detail": "not implemented"}


@router.get("/{farm_id}/water")
async def get_farm_water(farm_id: str):
    """Get water consumption vs quota for a farm."""
    return {"farm_id": farm_id, "quota_m3": 0, "estimated_consumption_m3": 0}

"""Water budget endpoints.

Tracks the regional water balance:
- Inputs: desalination (30 Mm3/year) + groundwater (declining)
- Outputs: farm consumption (estimated from surface * Kc * ET0)
- Balance: surplus or deficit this month/year
"""

from __future__ import annotations

from fastapi import APIRouter

router = APIRouter()


@router.get("/budget")
async def get_water_budget():
    """Current regional water budget (inputs vs outputs)."""
    return {
        "inputs": {
            "desalination_m3_year": 30_000_000,
            "groundwater_m3_year": 0,  # TODO: from aquifer model
        },
        "outputs": {
            "irrigation_m3_year": 0,  # TODO: from farm consumption
            "drinking_m3_year": 7_000_000,
        },
        "balance_m3_year": 0,
    }


@router.get("/aquifer")
async def get_aquifer_status():
    """Groundwater level and trend."""
    return {
        "level_m": 0,  # TODO: from piezometric data
        "trend_m_per_year": -1.5,
        "saltwater_intrusion_km": 11.0,
    }


@router.get("/allocation")
async def get_allocation():
    """Current water allocation per farm."""
    return {"allocations": []}

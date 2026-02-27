"""Water budget calculation for Dakhla-Oued Eddahab.

Computes the regional water balance:
    Available = desalination_capacity + groundwater_sustainable_yield
    Demand    = sum(farm_area * Kc * ET0) for all farms
    Balance   = Available - Demand

Kc values from FAO-56 adapted for greenhouse agriculture in arid zones.
"""

from __future__ import annotations

import json
import logging
from pathlib import Path

import numpy as np

logger = logging.getLogger(__name__)

# Greenhouse crop coefficients (FAO-56, adjusted for covered cultivation)
# Greenhouses reduce ET by ~30-40% vs open field due to reduced wind/radiation
GREENHOUSE_KC: dict[str, dict[str, float]] = {
    "tomato": {
        "kc_ini": 0.40, "kc_mid": 0.85, "kc_end": 0.55,
        "season_months": [10, 11, 12, 1, 2, 3, 4, 5],  # Oct-May
    },
    "cherry_tomato": {
        "kc_ini": 0.40, "kc_mid": 0.85, "kc_end": 0.55,
        "season_months": [10, 11, 12, 1, 2, 3, 4, 5],
    },
    "melon": {
        "kc_ini": 0.35, "kc_mid": 0.75, "kc_end": 0.50,
        "season_months": [11, 12, 1, 2, 3, 4],  # Nov-Apr
    },
    "blueberry": {
        "kc_ini": 0.30, "kc_mid": 0.70, "kc_end": 0.45,
        "season_months": list(range(1, 13)),  # Year-round
    },
}

# Desalination plant capacity (planned)
DESALINATION_M3_YEAR = 30_000_000  # 30 Mm3/year for irrigation
DESALINATION_M3_MONTH = DESALINATION_M3_YEAR / 12


def estimate_farm_water_need(
    area_ha: float,
    crop: str,
    et0_mm_day: float,
    month: int,
) -> float:
    """Estimate monthly water need for a single farm (m3).

    Args:
        area_ha: Farm greenhouse area in hectares.
        crop: Crop type (tomato, melon, blueberry, etc.).
        et0_mm_day: Reference ET for the month (mm/day).
        month: Calendar month (1-12).

    Returns:
        Estimated water need in cubic meters for the month.
    """
    kc_data = GREENHOUSE_KC.get(crop, GREENHOUSE_KC["tomato"])

    # Check if crop is in season
    if month not in kc_data["season_months"]:
        return 0.0

    # Simple Kc interpolation (mid-season for most of the year)
    kc = kc_data["kc_mid"]

    # ETc = Kc * ET0 (mm/day)
    etc_mm_day = kc * et0_mm_day

    # Convert to m3/month: mm/day * 10 m3/ha/mm * area_ha * 30 days
    days_in_month = 30
    water_m3 = etc_mm_day * 10.0 * area_ha * days_in_month

    return water_m3


def compute_regional_budget(
    farms: list[dict],
    et0_mm_day: float,
    month: int,
    desalination_online: bool = False,
    groundwater_m3_month: float = 0.0,
) -> dict:
    """Compute the regional water budget for a given month.

    Args:
        farms: List of farm dicts with 'area_ha' and 'crop' keys.
        et0_mm_day: Reference ET for the month.
        month: Calendar month (1-12).
        desalination_online: Whether the desalination plant is operational.
        groundwater_m3_month: Sustainable groundwater extraction (m3/month).

    Returns:
        Budget dict with inputs, demands, balance, and per-farm details.
    """
    # Inputs
    desal_input = DESALINATION_M3_MONTH if desalination_online else 0.0
    total_input = desal_input + groundwater_m3_month

    # Demands per farm
    farm_demands = []
    total_demand = 0.0

    for farm in farms:
        need = estimate_farm_water_need(
            area_ha=farm["area_ha"],
            crop=farm.get("crop", "tomato"),
            et0_mm_day=et0_mm_day,
            month=month,
        )
        farm_demands.append({
            "farm_id": farm.get("farm_id", "unknown"),
            "crop": farm.get("crop", "tomato"),
            "area_ha": farm["area_ha"],
            "demand_m3": need,
        })
        total_demand += need

    balance = total_input - total_demand

    return {
        "month": month,
        "inputs": {
            "desalination_m3": desal_input,
            "groundwater_m3": groundwater_m3_month,
            "total_m3": total_input,
        },
        "demand": {
            "total_m3": total_demand,
            "n_farms": len(farms),
        },
        "balance_m3": balance,
        "status": "surplus" if balance >= 0 else "deficit",
        "farm_demands": farm_demands,
    }

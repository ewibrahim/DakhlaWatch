"""Tests for water budget calculations."""

from api.services.water_budget import (
    DESALINATION_M3_MONTH,
    compute_regional_budget,
    estimate_farm_water_need,
)


class TestFarmWaterNeed:
    def test_tomato_in_season(self):
        """Tomato in January (in season) should require water."""
        need = estimate_farm_water_need(area_ha=5.0, crop="tomato", et0_mm_day=4.0, month=1)
        assert need > 0
        # 0.85 * 4.0 * 10 * 5.0 * 30 = 5100 m3
        assert abs(need - 5100.0) < 1.0

    def test_tomato_off_season(self):
        """Tomato in August (off season) should need zero water."""
        need = estimate_farm_water_need(area_ha=5.0, crop="tomato", et0_mm_day=5.0, month=8)
        assert need == 0.0

    def test_melon_in_season(self):
        need = estimate_farm_water_need(area_ha=3.0, crop="melon", et0_mm_day=3.5, month=2)
        assert need > 0

    def test_blueberry_year_round(self):
        """Blueberry is year-round, should need water in any month."""
        for month in range(1, 13):
            need = estimate_farm_water_need(area_ha=1.0, crop="blueberry", et0_mm_day=4.0, month=month)
            assert need > 0

    def test_zero_area(self):
        need = estimate_farm_water_need(area_ha=0.0, crop="tomato", et0_mm_day=4.0, month=1)
        assert need == 0.0

    def test_unknown_crop_defaults_to_tomato(self):
        need = estimate_farm_water_need(area_ha=5.0, crop="unknown_crop", et0_mm_day=4.0, month=1)
        tomato = estimate_farm_water_need(area_ha=5.0, crop="tomato", et0_mm_day=4.0, month=1)
        assert need == tomato


class TestRegionalBudget:
    def test_empty_farms(self):
        result = compute_regional_budget(farms=[], et0_mm_day=4.0, month=1)
        assert result["demand"]["total_m3"] == 0
        assert result["demand"]["n_farms"] == 0

    def test_with_desalination(self):
        farms = [{"farm_id": "f1", "area_ha": 10, "crop": "tomato"}]
        result = compute_regional_budget(
            farms=farms, et0_mm_day=4.0, month=1, desalination_online=True
        )
        assert result["inputs"]["desalination_m3"] == DESALINATION_M3_MONTH
        assert result["inputs"]["total_m3"] > 0

    def test_without_desalination(self):
        farms = [{"farm_id": "f1", "area_ha": 10, "crop": "tomato"}]
        result = compute_regional_budget(
            farms=farms, et0_mm_day=4.0, month=1, desalination_online=False
        )
        assert result["inputs"]["desalination_m3"] == 0

    def test_deficit_status(self):
        """Many farms + no desalination = deficit."""
        farms = [{"farm_id": f"f{i}", "area_ha": 50, "crop": "tomato"} for i in range(20)]
        result = compute_regional_budget(
            farms=farms, et0_mm_day=5.0, month=1,
            desalination_online=False, groundwater_m3_month=100_000,
        )
        assert result["status"] == "deficit"

    def test_surplus_with_desalination(self):
        """Small farms + desalination = surplus."""
        farms = [{"farm_id": "f1", "area_ha": 1, "crop": "melon"}]
        result = compute_regional_budget(
            farms=farms, et0_mm_day=3.0, month=2, desalination_online=True,
        )
        assert result["status"] == "surplus"

    def test_farm_demands_list(self):
        farms = [
            {"farm_id": "f1", "area_ha": 5, "crop": "tomato"},
            {"farm_id": "f2", "area_ha": 3, "crop": "melon"},
        ]
        result = compute_regional_budget(farms=farms, et0_mm_day=4.0, month=1)
        assert len(result["farm_demands"]) == 2
        assert result["farm_demands"][0]["farm_id"] == "f1"
        assert result["farm_demands"][1]["farm_id"] == "f2"

<div align="center">

# DakhlaWatch

**Water Budget Management for Dakhla-Oued Eddahab Greenhouses**

**Gestion du budget hydrique des serres de Dakhla-Oued Eddahab**

<br/>

<img src="https://img.shields.io/badge/python-3.11+-3776AB?logo=python&logoColor=white" alt="Python 3.11+" />
<img src="https://img.shields.io/badge/FastAPI-0.115+-009688?logo=fastapi&logoColor=white" alt="FastAPI" />
<img src="https://img.shields.io/badge/Sentinel--2-Copernicus-003399" alt="Sentinel-2" />
<img src="https://img.shields.io/badge/License-MIT-yellow" alt="MIT License" />

</div>

---

## Context / Contexte

Dakhla-Oued Eddahab is a Saharan region in southern Morocco where ~1,000 hectares of greenhouse agriculture (tomatoes, melons, blueberries) depend entirely on groundwater. The aquifer is in crisis:

- **Rainfall: < 50 mm/year** &mdash; zero natural recharge
- **Groundwater dropped 15 meters in 10 years**
- **Saltwater intrusion: 11 km inland** from overpumping
- **Annual water deficit: 60 million m&sup3;**

A **desalination plant (37 Mm&sup3;/year)** powered by wind energy is coming online, with 30 Mm&sup3; allocated for irrigation. Someone needs to manage who gets how much.

**DakhlaWatch** is a decision-support tool for the regional agriculture directorate to:

1. **Inventory** all greenhouse exploitations via Sentinel-2 satellite
2. **Track** the water budget (desalination + groundwater vs. consumption)
3. **Allocate** water quotas based on farm size, crop type, and season
4. **Monitor** aquifer levels and detect unauthorized expansion
5. **Alert** when consumption exceeds available resources

## Architecture

```
DakhlaWatch/
├── api/                     FastAPI backend
│   ├── app.py               Main application
│   ├── config.py            Pydantic settings
│   ├── routers/
│   │   ├── farms.py         Farm registry CRUD
│   │   ├── water.py         Water budget & allocation
│   │   ├── satellite.py     Sentinel-2 greenhouse detection
│   │   └── weather.py       Open-Meteo ET0 & forecast
│   └── services/
│       ├── weather.py       Open-Meteo client (free, no key)
│       └── water_budget.py  Water balance calculations (FAO-56 Kc)
│
├── dashboard/               Web frontend
│   ├── templates/           Jinja2 HTML
│   └── static/              JS, CSS
│
├── data/                    Static data & database
├── scripts/                 Data acquisition tools
├── tests/                   pytest test suite
└── docs/                    Documentation
```

## Data Sources

| Source | Type | Usage | Auth |
|:-------|:-----|:------|:-----|
| **Sentinel-2** | Satellite (10m) | Greenhouse detection, NDVI | Copernicus credentials |
| **Open-Meteo** | Weather API | ET0, temperature, precipitation | Free, no key |
| **ERA5** | Reanalysis | Historical climate (1950-present) | Free via Open-Meteo |
| **FAO-56** | Crop coefficients | Kc values for greenhouse crops | Built-in |
| **DRA Dakhla** | Regional data | Farm registry, aquifer levels, quotas | Via directorate |

## Quick Start

```bash
# Clone
git clone https://github.com/your-org/dakhlawatch.git
cd dakhlawatch

# Install
pip install -e ".[dev]"

# Test
pytest

# Run
uvicorn api.app:app --reload    # http://127.0.0.1:8000
```

## Water Budget Model

Monthly water balance per farm:

```
ETc = Kc * ET0                          (mm/day, FAO-56)
Demand = ETc * 10 * area_ha * 30        (m3/month)
Available = desalination + groundwater   (m3/month)
Balance = Available - sum(Demand)        (m3/month)
```

Greenhouse Kc values (FAO-56, adjusted for covered cultivation):

| Crop | Kc_ini | Kc_mid | Kc_end | Season |
|:-----|:-------|:-------|:-------|:-------|
| Tomato | 0.40 | 0.85 | 0.55 | Oct-May |
| Melon | 0.35 | 0.75 | 0.50 | Nov-Apr |
| Blueberry | 0.30 | 0.70 | 0.45 | Year-round |

---

<div align="center">

MIT License

</div>

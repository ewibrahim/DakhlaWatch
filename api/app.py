"""DakhlaWatch — Water budget management for Dakhla-Oued Eddahab.

Monitors greenhouse agriculture water consumption against available
resources (groundwater + desalination) in the Dakhla region.
"""

from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from api.config import settings
from api.routers import farms, satellite, water, weather


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup / shutdown."""
    yield


app = FastAPI(
    title="DakhlaWatch",
    description="Water budget management for Dakhla-Oued Eddahab greenhouses",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(farms.router, prefix="/api/farms", tags=["farms"])
app.include_router(water.router, prefix="/api/water", tags=["water"])
app.include_router(satellite.router, prefix="/api/satellite", tags=["satellite"])
app.include_router(weather.router, prefix="/api/weather", tags=["weather"])

# Static files & templates
app.mount("/static", StaticFiles(directory="dashboard/static"), name="static")
templates = Jinja2Templates(directory="dashboard/templates")


@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "DakhlaWatch", "version": "0.1.0"}

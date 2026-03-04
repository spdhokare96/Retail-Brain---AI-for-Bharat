"""Retail Brain OS — FastAPI Entry Point."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.config import settings
from app.database import init_db
from app.utils.csv_importer import run_import

from app.routers import (
    dashboard,
    forecast,
    customers,
    pricing,
    narrative,
    simulation,
    emotion,
    advisor,
    routes,
    ws,
    actions,
    retail_data,
    sentiment,
    competitor,
    shelf,
    voice,
    onboarding,
    demo,
    anomaly,
    live,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup: init DB, import CSV data, pre-load models."""
    print("=" * 50)
    print("  Retail Brain OS — Starting up...")
    print("=" * 50)

    # Initialize database and import data
    await init_db()
    await run_import()

    print("[OK] All systems operational")
    yield
    print("Retail Brain OS — Shutting down...")


app = FastAPI(
    title="Retail Brain OS",
    description="AI-powered retail intelligence operating system",
    version="2.0.0",
    lifespan=lifespan,
)

# CORS — allow frontend dev server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files for pipeline visualizations
data_path = Path(settings.data_dir)
if data_path.exists():
    app.mount("/static/data", StaticFiles(directory=str(data_path)), name="data")

# Register routers
app.include_router(dashboard.router)
app.include_router(forecast.router)
app.include_router(customers.router)
app.include_router(pricing.router)
app.include_router(narrative.router)
app.include_router(simulation.router)
app.include_router(emotion.router)
app.include_router(advisor.router)
app.include_router(routes.router)
app.include_router(ws.router)
app.include_router(actions.router)
app.include_router(retail_data.router)
app.include_router(sentiment.router)
app.include_router(competitor.router)
app.include_router(shelf.router)
app.include_router(voice.router)
app.include_router(onboarding.router)
app.include_router(demo.router)
app.include_router(anomaly.router)
app.include_router(live.router)


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": "retail-brain-os",
        "version": "2.0.0",
        "environment": settings.environment,
    }

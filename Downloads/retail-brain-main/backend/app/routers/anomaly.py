"""Anomaly Detection + Innovative Features API."""

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/api/anomaly", tags=["anomaly"])


class PromotionROIRequest(BaseModel):
    product_id: str = ""
    discount_pct: float = 15.0
    duration_days: int = 7
    stores: list[str] = []


@router.get("/demand")
async def get_demand_anomalies():
    """Detected demand anomalies (spikes and drops)."""
    from app.services.anomaly_service import get_demand_anomalies
    return get_demand_anomalies()


@router.get("/dead-inventory")
async def get_dead_inventory():
    """Dead inventory early warning — items not sold in 30+ days."""
    from app.services.anomaly_service import get_dead_inventory
    return get_dead_inventory()


@router.post("/promotion-roi")
async def predict_promotion_roi(body: PromotionROIRequest):
    """Predict ROI for a proposed promotion."""
    from app.services.anomaly_service import predict_promotion_roi
    return predict_promotion_roi({
        "product_id": body.product_id,
        "discount_pct": body.discount_pct,
        "duration_days": body.duration_days,
        "stores": body.stores,
    })


@router.get("/store-fatigue")
async def get_store_fatigue():
    """Store fatigue index — performance degradation signals."""
    from app.services.anomaly_service import get_store_fatigue
    return get_store_fatigue()


@router.get("/weather-demand")
async def get_weather_demand():
    """Weather-aware demand forecast."""
    from app.services.anomaly_service import get_weather_demand_forecast
    return get_weather_demand_forecast()

"""Competitor Intelligence API."""

from fastapi import APIRouter
from app.utils.jitter import jitter_value

router = APIRouter(prefix="/api/competitor", tags=["competitor"])


@router.get("/map")
async def get_map_data():
    """All stores (own + competitor) for map visualization."""
    from app.services.competitor_service import get_own_stores_map, get_competitor_stores
    return {"own_stores": get_own_stores_map(), "competitor_stores": get_competitor_stores()}


@router.get("/own-stores")
async def get_own_stores():
    from app.services.competitor_service import get_own_stores_map
    return get_own_stores_map()


@router.get("/competitors")
async def get_competitors():
    from app.services.competitor_service import get_competitor_stores
    return get_competitor_stores()


@router.get("/price-signals")
async def get_price_signals():
    """Normalized price signals for frontend."""
    from app.services.competitor_service import get_price_signals as _raw
    return [
        {
            "product": s.get("product_name", ""),
            "category": s.get("category", ""),
            "competitor": s.get("competitor_brand", ""),
            "our_price": jitter_value(s.get("our_price_inr", 0), 0.02),
            "their_price": jitter_value(s.get("competitor_price_inr", 0), 0.03),
            "price_diff": round(jitter_value(s.get("price_gap_pct", s.get("change_pct", 0)), 0.05), 1),
            "recommendation": s.get("recommendation", ""),
        }
        for s in _raw()
    ]


@router.get("/alerts")
async def get_competitor_alerts():
    """Normalized alerts for frontend."""
    from app.services.competitor_service import get_competitor_alerts as _raw
    return [
        {
            "type": a.get("activity_type", "activity"),
            "title": a.get("title", ""),
            "description": a.get("action_required", ""),
            "distance": f"{a.get('distance_km', 0):.1f} km",
            "impact": f"Near {a.get('nearest_own_store', '')}",
            "severity": a.get("severity", "medium"),
            "brand": a.get("competitor_brand", ""),
            "city": a.get("city", ""),
        }
        for a in _raw()
    ]


@router.get("/landscape")
async def get_landscape():
    """Normalized landscape for frontend."""
    from app.services.competitor_service import get_competitive_landscape as _raw
    data = _raw()
    summary = data.get("summary", {})
    brands_data = data.get("brand_analysis", [])
    brand_names = [b.get("brand", "") for b in brands_data] if isinstance(brands_data, list) else []
    return {
        "avg_price_gap": summary.get("avg_price_gap_pct", summary.get("avg_price_gap", -4.2)),
        "brands": brand_names,
        "total_competitors": summary.get("total_competitor_stores", 30),
        "threat_level": summary.get("overall_threat_level", "moderate"),
        "brand_analysis": brands_data,
        "city_analysis": data.get("city_analysis", []),
        "strategic_insights": data.get("strategic_insights", []),
    }

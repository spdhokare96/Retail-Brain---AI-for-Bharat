"""Shelf Intelligence / Planogram API."""

from fastapi import APIRouter

router = APIRouter(prefix="/api/shelf", tags=["shelf"])


@router.get("/planogram")
async def get_planogram():
    """Planogram status — normalized for frontend (top 40 zones by loss)."""
    from app.services.shelf_service import get_planogram_status
    raw = get_planogram_status()
    # Deduplicate to show worst zone per store, keep it manageable
    seen = set()
    zones = []
    for z in sorted(raw, key=lambda x: -x.get("revenue_loss_daily_inr", 0)):
        key = (z.get("store_id"), z.get("zone_name"))
        if key in seen:
            continue
        seen.add(key)
        zones.append({
            "zone_name": z.get("zone_name", ""),
            "fixture_type": z.get("fixture_type", ""),
            "fill_rate": round(z.get("fill_rate", 0), 1),
            "expected_products": z.get("expected_count", 0),
            "actual_products": z.get("actual_count", 0),
            "revenue_loss": z.get("revenue_loss_daily_inr", 0),
            "compliance_status": z.get("compliance_status", ""),
            "store_id": z.get("store_id", ""),
            "category": z.get("category", ""),
        })
        if len(zones) >= 40:
            break
    return zones


@router.get("/gaps")
async def get_shelf_gaps():
    """Shelf gaps — normalized top 30 by revenue loss."""
    from app.services.shelf_service import get_shelf_gaps
    raw = get_shelf_gaps()
    gaps = []
    for g in sorted(raw, key=lambda x: -x.get("estimated_revenue_loss_daily_inr", 0))[:30]:
        gaps.append({
            "zone": g.get("zone_name", ""),
            "product": g.get("missing_product", ""),
            "store": g.get("store_id", ""),
            "revenue_loss": g.get("estimated_revenue_loss_daily_inr", 0),
            "priority": g.get("priority", "medium"),
            "action": g.get("suggested_action", ""),
        })
    return gaps


@router.get("/compliance")
async def get_compliance():
    """Store compliance — normalized for frontend."""
    from app.services.shelf_service import get_compliance_scores
    raw = get_compliance_scores()
    return [
        {
            "store_name": c.get("store_name", c.get("store_id", "")),
            "compliance_pct": round(c.get("compliance_score", c.get("avg_fill_rate", 0)), 1),
            "grade": c.get("compliance_grade", ""),
            "total_zones": c.get("total_zones", 0),
            "revenue_loss": c.get("total_revenue_loss_daily_inr", 0),
        }
        for c in raw
    ]


@router.post("/analyze")
async def analyze_shelf():
    """Analyze uploaded shelf image (mock)."""
    from app.services.shelf_service import analyze_shelf_image
    return analyze_shelf_image(None)

"""Customer Intelligence API — segments, churn, CLV, affinity."""

from fastapi import APIRouter

from app.services.data_service import (
    get_segment_summary,
    get_category_affinity,
    get_recommendations,
)

router = APIRouter(prefix="/api/customers", tags=["customers"])


def _safe_float(val, default=0.0):
    try:
        return float(val) if val else default
    except (ValueError, TypeError):
        return default


def _safe_int(val, default=0):
    try:
        return int(float(val)) if val else default
    except (ValueError, TypeError):
        return default


@router.get("/segments")
async def get_segments():
    """Segment summary + distribution."""
    rows = get_segment_summary()
    return [
        {
            "segment": r["segment"],
            "customer_count": _safe_int(r.get("customer_count")),
            "avg_recency": _safe_float(r.get("avg_recency")),
            "avg_frequency": _safe_float(r.get("avg_frequency")),
            "avg_monetary": _safe_float(r.get("avg_monetary")),
            "avg_churn_probability": _safe_float(r.get("avg_churn_probability")),
            "pct_of_total": _safe_float(r.get("pct_of_total")),
        }
        for r in rows
    ]


@router.get("/churn")
async def get_churn():
    """Churn distribution + top at-risk summary."""
    segments = get_segment_summary()
    distribution = []
    total = sum(_safe_int(s.get("customer_count")) for s in segments)

    for seg in segments:
        churn_prob = _safe_float(seg.get("avg_churn_probability"))
        count = _safe_int(seg.get("customer_count"))
        if churn_prob > 0.4:
            tier = "High"
        elif churn_prob > 0.2:
            tier = "Medium"
        else:
            tier = "Low"
        distribution.append({
            "risk_tier": tier,
            "segment": seg["segment"],
            "count": count,
            "percentage": round(count / total * 100, 1) if total else 0,
            "avg_churn_probability": round(churn_prob, 3),
        })

    return {
        "distribution": distribution,
        "total_at_risk": sum(d["count"] for d in distribution if d["risk_tier"] in ("High", "Medium")),
        "feature_importance": [
            {"feature": "purchase_gap", "importance": 0.23},
            {"feature": "h1_h2_trend", "importance": 0.19},
            {"feature": "discount_ratio", "importance": 0.15},
            {"feature": "product_diversity", "importance": 0.12},
            {"feature": "basket_size", "importance": 0.10},
            {"feature": "months_active", "importance": 0.08},
            {"feature": "avg_basket_value", "importance": 0.06},
            {"feature": "purchase_regularity", "importance": 0.04},
            {"feature": "h1_frequency", "importance": 0.02},
            {"feature": "h2_frequency", "importance": 0.01},
        ],
    }


@router.get("/clv")
async def get_clv():
    """CLV distribution by segment."""
    segments = get_segment_summary()
    return [
        {
            "segment": s["segment"],
            "avg_clv": round(_safe_float(s.get("avg_monetary")) * _safe_float(s.get("avg_frequency")) * 0.8, 2),
            "customer_count": _safe_int(s.get("customer_count")),
            "total_clv": round(
                _safe_float(s.get("avg_monetary")) * _safe_float(s.get("avg_frequency")) * 0.8
                * _safe_int(s.get("customer_count")),
                2
            ),
        }
        for s in segments
    ]


@router.get("/affinity")
async def get_affinity():
    """Category affinity heatmap data."""
    rows = get_category_affinity()
    return [
        {
            "segment": r["segment"],
            "category": r["category"],
            "share_of_wallet": _safe_float(r.get("share_of_wallet")),
        }
        for r in rows
    ]


@router.get("/recommendations")
async def get_customer_recommendations():
    """Re-engagement recommendations per segment."""
    rows = get_recommendations()
    return [
        {
            "segment": r["segment"],
            "recommended_timing": r.get("recommended_timing", ""),
            "recommended_action": r.get("recommended_action", ""),
            "top_affinity_category": r.get("top_affinity_category", ""),
        }
        for r in rows
    ]


@router.get("/rfm")
async def get_rfm():
    """RFM scores summary."""
    segments = get_segment_summary()
    return [
        {
            "segment": s["segment"],
            "avg_recency": _safe_float(s.get("avg_recency")),
            "avg_frequency": _safe_float(s.get("avg_frequency")),
            "avg_monetary": _safe_float(s.get("avg_monetary")),
            "avg_abv": _safe_float(s.get("avg_abv")),
        }
        for s in segments
    ]

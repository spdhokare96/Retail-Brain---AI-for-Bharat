"""Dashboard API — KPIs, alerts, model health, regional snapshot."""

import random
import time
from datetime import datetime, timedelta

from fastapi import APIRouter

from app.services.data_service import (
    compute_dashboard_kpis,
    compute_regional_snapshot,
    get_forecast_results,
    get_forecast_categories,
)
from app.utils.jitter import jitter_nested, jitter_value
from app.utils.sim_clock import (
    today_revenue, today_transactions, active_alert_count,
    day_progress, footfall_multiplier, rng_for,
)

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


@router.get("/kpis")
async def get_kpis():
    base = compute_dashboard_kpis()
    rng = rng_for("kpi", "minute")

    # Override with time-aware values
    base["today_revenue"] = today_revenue()
    base["active_alerts"] = active_alert_count()
    base["revenue_trend"] = round(day_progress() * 6.5 + rng.uniform(-1, 1), 1)
    base["churn_risk_count"] = max(0, base.get("churn_risk_count", 142) + rng.randint(-5, 5))
    base["rl_agent_savings"] = round(24000 * day_progress() * (1 + rng.uniform(-0.05, 0.05)))

    # Extra KPIs
    base["transactions_today"] = today_transactions()
    base["footfall_index"] = round(footfall_multiplier() * 100)

    return base


# ── Dynamic Alerts — mix static + live engine ──────────────

_STATIC_ALERTS = [
    {
        "id": 1, "type": "anomaly", "severity": "high",
        "title": "Electronics revenue dropped 23% in Pune stores",
        "body": "Isolation Forest detected unusual revenue decline across 6 Pune-region stores over the last 48 hours.",
        "store_id": 12, "resolved": False,
    },
    {
        "id": 2, "type": "stockout", "severity": "critical",
        "title": "ByteWave Tablets stock critical — 3 stores below safety level",
        "body": "Forecasted demand for Electronics exceeds current inventory at stores #12, #34, #67.",
        "store_id": 34, "resolved": False,
    },
    {
        "id": 3, "type": "churn", "severity": "medium",
        "title": "142 high-value customers flagged for churn this week",
        "body": "Random Forest model predicts 142 customers with >70% churn probability in the next 30 days.",
        "store_id": None, "resolved": False,
    },
    {
        "id": 4, "type": "pricing", "severity": "low",
        "title": "RL Agent found 18 margin optimization opportunities",
        "body": "Q-learning agent identified 18 products with suboptimal pricing after 14,200 training episodes.",
        "store_id": None, "resolved": False,
    },
    {
        "id": 5, "type": "narrative", "severity": "medium",
        "title": "New metro station announced near 3 FreshMart stores",
        "body": "Pune Municipal Corporation notice: metro Phase 2 station at Kothrud — 8-month horizon.",
        "store_id": None, "resolved": False,
    },
]


@router.get("/alerts")
async def get_alerts():
    now = datetime.utcnow()
    alerts = []
    for i, a in enumerate(_STATIC_ALERTS):
        alert = dict(a)
        alert["created_at"] = (now - timedelta(hours=i * 2 + 1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        alerts.append(alert)

    # Pull recent critical/warning events from live engine
    try:
        from app.services.live_engine import get_recent_events
        live = get_recent_events(10)
        for ev in live:
            if ev.get("severity") in ("critical", "warning"):
                alerts.insert(0, {
                    "id": hash(ev.get("id", "")) % 10000,
                    "type": ev.get("event_type", "live"),
                    "severity": "high" if ev["severity"] == "critical" else "medium",
                    "title": ev.get("title", ""),
                    "body": ev.get("detail", ""),
                    "store_id": None,
                    "resolved": False,
                    "created_at": ev.get("timestamp", now.strftime("%Y-%m-%dT%H:%M:%SZ")),
                })
                if len(alerts) >= 8:
                    break
    except Exception:
        pass

    return alerts


@router.get("/model-health")
async def get_model_health():
    return jitter_nested({
        "nbeats_mape": {
            "overall": 14.7,
            "Beauty": 15.6,
            "Clothing": 10.4,
            "Electronics": 19.4,
            "Home": 16.7,
            "Groceries": 12.1,
        },
        "churn_auc": 0.87,
        "rl_accuracy": 0.72,
        "emotion_f1": 0.83,
    }, pct=0.01)


@router.get("/regional-snapshot")
async def get_regional_snapshot():
    base = compute_regional_snapshot()
    return jitter_nested(base, pct=0.02)


@router.get("/sales-trend")
async def get_sales_trend():
    """Weekly sales trend — today's data point grows in real-time."""
    forecasts = get_forecast_results()
    date_totals: dict[str, float] = {}
    for f in forecasts:
        d = f.get("date", "")
        rev = float(f.get("predicted_revenue", 0))
        date_totals[d] = date_totals.get(d, 0) + rev

    rng = rng_for("sales_trend", "minute")
    today_str = datetime.now().strftime("%Y-%m-%d")
    result = []
    for d, v in sorted(date_totals.items()):
        result.append({
            "date": d,
            "revenue": round(v * (1 + rng.uniform(-0.02, 0.02)), 2),
        })

    # Append today's live data point
    result.append({
        "date": today_str,
        "revenue": today_revenue(),
    })

    return result

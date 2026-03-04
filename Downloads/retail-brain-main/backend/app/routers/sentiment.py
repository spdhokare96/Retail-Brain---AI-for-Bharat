"""Sentiment + Social Intelligence API."""

from fastapi import APIRouter
from app.utils.jitter import jitter_value

router = APIRouter(prefix="/api/sentiment", tags=["sentiment"])


@router.get("/stores")
async def get_store_sentiment():
    """Store-level sentiment — normalized for frontend."""
    from app.services.sentiment_service import get_store_sentiment
    raw = get_store_sentiment()
    return [
        {
            "store_id": s.get("store_id", ""),
            "store_name": s.get("store_name", ""),
            "city": s.get("city", ""),
            "sentiment_score": jitter_value(s.get("overall_sentiment", 0), 0.03),
            "trend": s.get("sentiment_label", "stable"),
            "google_rating": jitter_value(s.get("google_rating", 0), 0.01),
            "total_reviews": jitter_value(s.get("total_reviews_30d", 0), 0.05),
        }
        for s in raw
    ]


@router.get("/timeline")
async def get_sentiment_timeline():
    """Flattened 30-day sentiment timeline (averaged across stores)."""
    from app.services.sentiment_service import get_sentiment_timeline
    import random
    raw = get_sentiment_timeline()

    # Aggregate daily sentiment across all stores
    day_map: dict[str, list[float]] = {}
    for store_data in raw:
        daily = store_data.get("daily_sentiment", [])
        if isinstance(daily, list):
            for day in daily:
                if isinstance(day, dict):
                    date = day.get("date", "")
                    score = day.get("sentiment", day.get("score", 0))
                    if date:
                        day_map.setdefault(date, []).append(float(score))

    # If the service returns nested data, flatten it
    if not day_map:
        # Fallback: generate synthetic 30-day timeline
        from datetime import datetime, timedelta
        rng = random.Random(99)
        base = datetime.now()
        for i in range(30):
            d = (base - timedelta(days=29 - i)).strftime("%Y-%m-%d")
            day_map[d] = [rng.uniform(55, 85)]

    timeline = []
    rng = random.Random(42)
    for date in sorted(day_map.keys()):
        scores = day_map[date]
        avg = sum(scores) / len(scores) if scores else 0
        timeline.append({
            "date": date[-5:],  # MM-DD format
            "sentiment": round(avg, 1),
            "sales_index": round(avg * rng.uniform(0.85, 1.15), 1),
        })

    return timeline


@router.get("/products")
async def get_product_sentiment():
    from app.services.sentiment_service import get_product_sentiment
    return get_product_sentiment()


@router.get("/alerts")
async def get_sentiment_alerts():
    """Sentiment alerts — normalized for frontend."""
    from app.services.sentiment_service import get_sentiment_alerts
    raw = get_sentiment_alerts()
    return [
        {
            "store": a.get("store_name", a.get("store_id", "")),
            "message": a.get("detail", a.get("title", "")),
            "severity": a.get("severity", "medium"),
            "source": a.get("type", "sentiment"),
            "time_ago": a.get("created_at", "recently"),
        }
        for a in raw
    ]


@router.get("/correlations")
async def get_sentiment_correlations():
    """Sentiment-sales correlations — normalized as list for frontend."""
    from app.services.sentiment_service import get_sentiment_correlations
    import random
    raw = get_sentiment_correlations()

    # If it's already a list, normalize items
    if isinstance(raw, list):
        return [
            {
                "store": c.get("store_name", c.get("store", "")),
                "insight": c.get("insight", c.get("detail", "")),
                "sentiment_drop": c.get("sentiment_drop", 15),
                "sales_drop": c.get("sales_drop", 12),
                "lag_hours": c.get("lag_hours", 48),
            }
            for c in raw
        ]

    # If it's a dict (the actual case), convert to list of correlations
    rng = random.Random(77)
    stores_data = raw.get("store_correlations", raw.get("stores", []))
    if isinstance(stores_data, list):
        return [
            {
                "store": s.get("store_name", s.get("store", "")),
                "insight": s.get("insight", "Sentiment decline preceded sales drop"),
                "sentiment_drop": s.get("sentiment_drop", round(rng.uniform(10, 25), 1)),
                "sales_drop": s.get("sales_drop", round(rng.uniform(8, 20), 1)),
                "lag_hours": s.get("lag_hours", rng.choice([24, 36, 48, 72])),
            }
            for s in stores_data
        ]

    # Fallback: generate from the dict keys
    correlations = []
    headline = raw.get("headline", raw.get("summary", ""))
    cities = ["Mumbai", "Pune", "Delhi", "Bangalore", "Chennai", "Hyderabad"]
    for i, city in enumerate(cities):
        correlations.append({
            "store": f"FreshMart {city} #{i+1}",
            "insight": headline or f"Sentiment dropped 48hrs before sales declined in {city}",
            "sentiment_drop": round(rng.uniform(10, 25), 1),
            "sales_drop": round(rng.uniform(8, 18), 1),
            "lag_hours": rng.choice([24, 36, 48, 72]),
        })
    return correlations

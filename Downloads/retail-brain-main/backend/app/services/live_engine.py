"""Live Data Injection Engine — Makes the system feel alive and continuously reasoning.

This engine generates real-time events that simulate an AI operating system
continuously monitoring, detecting, and recommending. Events are pushed via
WebSocket and can also be polled via REST.
"""

import random
import time
from datetime import datetime, timedelta
from typing import Any
from collections import deque

_rng = random.Random(int(time.time()))

# Event store — circular buffer of recent events
_event_buffer: deque = deque(maxlen=200)
_injection_log: list[dict] = []

# ── Event Templates ──────────────────────────────────

CITIES = ["Mumbai", "Pune", "Delhi", "Bangalore", "Chennai", "Hyderabad", "Kolkata", "Jaipur"]
PRODUCTS = [
    "Linen Shirt", "Denim Jeans", "Polo T-Shirt", "Anarkali Kurta", "Running Shoes",
    "TWS Earbuds", "Smartwatch", "Face Serum", "Leather Belt", "Cotton Saree",
    "Banarasi Saree", "Kids Frock", "Blazer", "Formal Shoes", "Lipstick Set",
]
CATEGORIES = ["Menswear", "Womenswear", "Kids", "Footwear", "Accessories", "Beauty", "Electronics"]
STORES = [f"FM-{i:02d}" for i in range(1, 51)]
COMPETITOR_BRANDS = ["Reliance Trends", "Shoppers Stop", "Lifestyle", "Westside", "Max Fashion", "Zara"]


def _ts() -> str:
    return datetime.utcnow().isoformat() + "Z"


def _generate_sale_event() -> dict:
    product = _rng.choice(PRODUCTS)
    city = _rng.choice(CITIES)
    store = _rng.choice(STORES)
    qty = _rng.randint(1, 5)
    price = _rng.randint(400, 8000)
    return {
        "type": "sale",
        "severity": "info",
        "title": f"Sale: {qty}x {product}",
        "detail": f"{store} ({city}) — ₹{price * qty:,}",
        "data": {"product": product, "city": city, "store": store, "qty": qty, "amount": price * qty},
        "timestamp": _ts(),
        "icon": "shopping-cart",
    }


def _generate_anomaly_event() -> dict:
    product = _rng.choice(PRODUCTS)
    city = _rng.choice(CITIES)
    direction = _rng.choice(["spike", "drop"])
    pct = _rng.randint(25, 180)
    return {
        "type": "anomaly",
        "severity": "warning",
        "title": f"Demand {direction}: {product}",
        "detail": f"{pct}% {'above' if direction == 'spike' else 'below'} normal in {city}",
        "data": {"product": product, "city": city, "direction": direction, "pct": pct},
        "timestamp": _ts(),
        "icon": "activity",
    }


def _generate_stockout_event() -> dict:
    product = _rng.choice(PRODUCTS)
    store = _rng.choice(STORES)
    city = _rng.choice(CITIES)
    remaining = _rng.randint(1, 8)
    return {
        "type": "stockout_risk",
        "severity": "critical",
        "title": f"Low stock: {product}",
        "detail": f"Only {remaining} units left at {store} ({city})",
        "data": {"product": product, "store": store, "city": city, "remaining": remaining},
        "timestamp": _ts(),
        "icon": "alert-triangle",
    }


def _generate_competitor_event() -> dict:
    brand = _rng.choice(COMPETITOR_BRANDS)
    city = _rng.choice(CITIES)
    action = _rng.choice(["price cut", "flash sale", "new store opening", "promotion launched"])
    return {
        "type": "competitor",
        "severity": "warning",
        "title": f"{brand}: {action}",
        "detail": f"Detected in {city} — may impact nearby stores",
        "data": {"brand": brand, "city": city, "action": action},
        "timestamp": _ts(),
        "icon": "eye",
    }


def _generate_weather_event() -> dict:
    city = _rng.choice(CITIES)
    condition = _rng.choice(["heavy rain", "heatwave", "thunderstorm", "clear skies"])
    impact = _rng.choice(["footfall -15%", "footfall -22%", "footfall +8%", "no impact"])
    return {
        "type": "weather",
        "severity": "info" if "+" in impact or "no" in impact else "warning",
        "title": f"Weather alert: {city}",
        "detail": f"{condition.title()} forecast — expected {impact}",
        "data": {"city": city, "condition": condition, "impact": impact},
        "timestamp": _ts(),
        "icon": "cloud",
    }


def _generate_sentiment_event() -> dict:
    store = _rng.choice(STORES)
    city = _rng.choice(CITIES)
    source = _rng.choice(["Google Reviews", "Twitter/X", "App Reviews", "Complaint Portal"])
    change = _rng.choice(["declining", "improving", "spike in negative reviews"])
    return {
        "type": "sentiment",
        "severity": "warning" if "declining" in change or "negative" in change else "info",
        "title": f"Sentiment {change}",
        "detail": f"{store} ({city}) via {source}",
        "data": {"store": store, "city": city, "source": source, "change": change},
        "timestamp": _ts(),
        "icon": "message-circle",
    }


def _generate_ai_insight() -> dict:
    insights = [
        ("Purchase Order recommended", "Linen Shirts projected to stockout in 5 days across 8 stores", "high"),
        ("Promotion opportunity", "Dead inventory: Winter Jackets aging 42 days — suggest 30% markdown", "medium"),
        ("Price match alert", "Reliance underpricing Denim Jeans by 12% in Mumbai cluster", "high"),
        ("Staff reallocation", "Weekend footfall +28% predicted — deploy flex pool at Delhi stores", "medium"),
        ("Churn risk detected", "2,340 premium customers showing declining purchase frequency", "critical"),
        ("Cross-sell opportunity", "Customers buying Kurtas have 73% affinity for Accessories", "low"),
        ("Replenishment needed", "Running Shoes below safety stock at 6 stores", "high"),
        ("Monsoon prep", "Rain forecast next 3 days — increase Rainwear inventory at coastal stores", "medium"),
    ]
    title, detail, severity = _rng.choice(insights)
    return {
        "type": "ai_insight",
        "severity": severity,
        "title": title,
        "detail": detail,
        "data": {},
        "timestamp": _ts(),
        "icon": "zap",
    }


# Event generators with weights
_EVENT_GENERATORS = [
    (_generate_sale_event, 40),
    (_generate_anomaly_event, 10),
    (_generate_stockout_event, 8),
    (_generate_competitor_event, 8),
    (_generate_weather_event, 7),
    (_generate_sentiment_event, 10),
    (_generate_ai_insight, 17),
]

_weighted_generators = []
for gen, weight in _EVENT_GENERATORS:
    _weighted_generators.extend([gen] * weight)


def generate_event() -> dict:
    """Generate a single random live event."""
    gen = _rng.choice(_weighted_generators)
    event = gen()
    event["id"] = f"evt-{int(time.time() * 1000)}-{_rng.randint(1000, 9999)}"
    _event_buffer.append(event)
    return event


def generate_event_batch(count: int = 5) -> list[dict]:
    """Generate a batch of events."""
    return [generate_event() for _ in range(count)]


_last_auto_gen: float = time.time()


def _auto_generate():
    """Auto-generate events based on elapsed time since last call.
    Called on every poll — creates 0-3 events depending on time gap."""
    global _last_auto_gen
    from app.utils.sim_clock import new_events_since
    count = new_events_since(_last_auto_gen, rate_per_minute=0.8)
    _last_auto_gen = time.time()
    for _ in range(min(count, 3)):
        generate_event()


def get_recent_events(limit: int = 50) -> list[dict]:
    """Get recent events from the buffer. Auto-generates new ones."""
    _auto_generate()
    events = list(_event_buffer)
    return events[-limit:]


def get_live_stats() -> dict:
    """Get real-time statistics from event buffer."""
    events = list(_event_buffer)
    now = datetime.utcnow()

    # Count by type in last 5 minutes
    recent = [e for e in events if e.get("timestamp", "")]
    type_counts: dict[str, int] = {}
    severity_counts: dict[str, int] = {}
    for e in recent:
        t = e.get("type", "unknown")
        s = e.get("severity", "info")
        type_counts[t] = type_counts.get(t, 0) + 1
        severity_counts[s] = severity_counts.get(s, 0) + 1

    # Calculate total sales from sale events
    total_sales = sum(
        e.get("data", {}).get("amount", 0)
        for e in recent if e.get("type") == "sale"
    )

    return {
        "total_events": len(recent),
        "events_by_type": type_counts,
        "events_by_severity": severity_counts,
        "total_sales_amount": total_sales,
        "active_alerts": severity_counts.get("critical", 0) + severity_counts.get("warning", 0),
        "ai_insights_generated": type_counts.get("ai_insight", 0),
        "last_updated": _ts(),
    }


# ── Manual Injection ──────────────────────────────────

def inject_event(event_type: str, data: dict) -> dict:
    """Manually inject a custom event into the stream."""
    event = {
        "id": f"inj-{int(time.time() * 1000)}-{_rng.randint(1000, 9999)}",
        "type": event_type,
        "severity": data.get("severity", "info"),
        "title": data.get("title", f"Manual {event_type}"),
        "detail": data.get("detail", ""),
        "data": data,
        "timestamp": _ts(),
        "icon": data.get("icon", "zap"),
        "injected": True,
    }
    _event_buffer.append(event)
    _injection_log.append(event)
    return event


def get_injection_log() -> list[dict]:
    """Get all manually injected events."""
    return list(_injection_log)


def inject_scenario(scenario: str) -> list[dict]:
    """Inject a pre-built scenario (multiple coordinated events)."""
    events = []

    if scenario == "competitor_attack":
        events.append(inject_event("competitor", {
            "severity": "critical",
            "title": "Reliance Trends: 50% Flash Sale",
            "detail": "Major flash sale launched near 4 of our Mumbai stores",
            "brand": "Reliance Trends", "city": "Mumbai",
            "icon": "eye",
        }))
        events.append(inject_event("ai_insight", {
            "severity": "high",
            "title": "AI: Counter-strategy prepared",
            "detail": "Recommending selective price match on 5 anchor products + loyalty bonus for existing customers",
            "icon": "zap",
        }))

    elif scenario == "monsoon_impact":
        events.append(inject_event("weather", {
            "severity": "warning",
            "title": "IMD: Heavy rainfall alert for Mumbai, Pune",
            "detail": "3-day continuous rain forecast — footfall expected to drop 20-25%",
            "city": "Mumbai", "icon": "cloud",
        }))
        events.append(inject_event("ai_insight", {
            "severity": "high",
            "title": "AI: Monsoon protocol activated",
            "detail": "Increasing Rainwear stock, shifting staff to online ops, flash sale on slow-movers",
            "icon": "zap",
        }))
        events.append(inject_event("stockout_risk", {
            "severity": "critical",
            "title": "Umbrellas running low",
            "detail": "Only 23 units across Mumbai stores — emergency PO recommended",
            "icon": "alert-triangle",
        }))

    elif scenario == "demand_spike":
        events.append(inject_event("anomaly", {
            "severity": "warning",
            "title": "Unexpected demand spike: Ethnic Wear",
            "detail": "340% above normal — possible viral social media trend",
            "icon": "activity",
        }))
        events.append(inject_event("ai_insight", {
            "severity": "high",
            "title": "AI: Opportunity detected",
            "detail": "Recommend emergency stock transfer from low-demand stores + increase online promotion",
            "icon": "zap",
        }))

    elif scenario == "churn_wave":
        events.append(inject_event("sentiment", {
            "severity": "critical",
            "title": "Sentiment crash at FM-05 Pune",
            "detail": "Google rating dropped from 4.2 to 3.1 in 48 hours — 47 negative reviews",
            "icon": "message-circle",
        }))
        events.append(inject_event("ai_insight", {
            "severity": "critical",
            "title": "AI: Customer retention emergency",
            "detail": "2,340 premium customers at risk — tiered win-back campaign prepared",
            "icon": "zap",
        }))

    else:
        events.append(inject_event("ai_insight", {
            "severity": "info",
            "title": f"Scenario '{scenario}' triggered",
            "detail": "Custom scenario injection",
            "icon": "zap",
        }))

    return events


# Pre-seed with some initial events
for _ in range(15):
    generate_event()

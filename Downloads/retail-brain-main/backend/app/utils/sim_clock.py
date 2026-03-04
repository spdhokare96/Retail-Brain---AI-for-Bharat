"""Simulation Clock — makes synthetic data time-aware.

Uses wall-clock time to simulate a retail day:
- Revenue accumulates from store open (9 AM) to close (10 PM)
- Footfall follows a double-peak pattern (lunch + evening rush)
- Metrics drift slowly over hours, not randomly per request
- New events/actions emerge as the "day" progresses

All functions are pure (no state) — they derive from the current time.
"""

import math
import random
import time
from datetime import datetime, timedelta


def now() -> datetime:
    """Current simulation time (just wall-clock)."""
    return datetime.now()


def day_progress() -> float:
    """How far through the retail day we are (0.0 = 9AM, 1.0 = 10PM).
    Before 9AM returns ~0.05, after 10PM returns ~1.0."""
    h = now().hour + now().minute / 60
    if h < 9:
        return 0.02 + h / 200  # tiny pre-open activity
    if h > 22:
        return 1.0
    return (h - 9) / 13  # 13 hours of trading


def footfall_multiplier() -> float:
    """Time-of-day footfall curve.
    Double peak: lunch (12-1PM) and evening rush (6-8PM).
    Returns 0.0-1.0 multiplier."""
    h = now().hour + now().minute / 60
    # Gaussian peaks at 12.5 and 19.0
    lunch = math.exp(-((h - 12.5) ** 2) / 2)
    evening = math.exp(-((h - 19.0) ** 2) / 3) * 1.4
    base = 0.15  # minimum activity
    return min(1.0, base + lunch + evening)


def hourly_seed() -> int:
    """Seed that changes every hour — for metrics that drift hourly."""
    return int(time.time() // 3600)


def minute_seed() -> int:
    """Seed that changes every minute — for finer-grained variation."""
    return int(time.time() // 60)


def daily_seed() -> int:
    """Seed that changes once per day — for daily-level data."""
    return int(time.time() // 86400)


def rng_for(domain: str, resolution: str = "minute") -> random.Random:
    """Get a deterministic RNG for a domain at a time resolution.

    Args:
        domain: e.g. 'dashboard', 'sentiment', 'voice'
        resolution: 'second', 'minute', 'hour', 'day'
    """
    seed_map = {
        "second": int(time.time()),
        "minute": minute_seed(),
        "hour": hourly_seed(),
        "day": daily_seed(),
    }
    base = seed_map.get(resolution, minute_seed())
    return random.Random(base + hash(domain) % 10000)


def today_revenue(daily_target: float = 2_400_000) -> float:
    """Simulated cumulative revenue for today.
    Grows through the day following the footfall curve.
    At end of day, approaches daily_target (±5%)."""
    progress = day_progress()
    rng = rng_for("revenue", "minute")
    # Revenue doesn't grow linearly — follows S-curve with noise
    base = daily_target * (1 - math.exp(-3.5 * progress))
    noise = rng.uniform(-0.02, 0.02)
    return round(base * (1 + noise))


def today_transactions(daily_target: int = 3200) -> int:
    """Simulated transaction count for today."""
    progress = day_progress()
    rng = rng_for("transactions", "minute")
    base = daily_target * progress
    noise = rng.uniform(-0.03, 0.03)
    return max(0, round(base * (1 + noise)))


def active_alert_count(base: int = 3) -> int:
    """Alerts accumulate through the day as systems detect issues."""
    progress = day_progress()
    rng = rng_for("alerts", "hour")
    # More alerts as the day goes on
    extra = int(progress * 8)  # up to 8 additional alerts
    jitter = rng.randint(-1, 1)
    return max(base, base + extra + jitter)


def sentiment_drift(base_score: float = 72.0) -> float:
    """Sentiment drifts slowly over hours (not randomly per request).
    Slight downward pressure during rush hours (stressed staff)."""
    rng = rng_for("sentiment", "hour")
    mult = footfall_multiplier()
    # Higher footfall → slightly lower sentiment
    stress = -2.5 * mult
    hourly_drift = rng.uniform(-1.5, 1.5)
    return round(base_score + stress + hourly_drift, 1)


def new_events_since(last_check_time: float, rate_per_minute: float = 0.8) -> int:
    """How many new events should have occurred since last check."""
    elapsed_minutes = (time.time() - last_check_time) / 60
    mult = footfall_multiplier()
    expected = elapsed_minutes * rate_per_minute * (0.3 + mult)
    rng = rng_for("events", "second")
    # Poisson-ish
    return max(0, int(expected + rng.uniform(-0.5, 0.5)))

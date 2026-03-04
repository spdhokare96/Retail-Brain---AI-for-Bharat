"""Social Intelligence & Sentiment Service.

Generates realistic mock sentiment data from simulated customer reviews,
social media mentions, Google ratings, and complaint tickets across stores.
Sentiment signals are designed to lead sales impacts by ~48 hours.
"""

import random
import math
from datetime import datetime, timedelta
from functools import lru_cache

# ── Seed for reproducibility ─────────────────────────────────
random.seed(42)

# ── Constants ─────────────────────────────────────────────────

STORES = [
    {"store_id": i, "name": f"FreshMart #{i:03d}", "city": city}
    for i, city in enumerate(
        [
            "Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai",
            "Delhi", "Delhi", "Delhi", "Delhi",
            "Pune", "Pune", "Pune", "Pune", "Pune", "Pune",
            "Bangalore", "Bangalore", "Bangalore", "Bangalore",
            "Hyderabad", "Hyderabad", "Hyderabad",
            "Chennai", "Chennai", "Chennai",
            "Kolkata", "Kolkata",
            "Ahmedabad", "Ahmedabad",
            "Jaipur", "Jaipur",
            "Lucknow", "Lucknow",
            "Kochi", "Kochi",
            "Chandigarh",
            "Indore",
            "Nagpur",
            "Vizag",
            "Coimbatore",
            "Bhopal",
            "Surat",
            "Vadodara",
            "Noida",
            "Gurgaon",
            "Gurgaon",
            "Thane",
            "Navi Mumbai",
            "Nashik",
        ],
        start=1,
    )
]

SENTIMENT_SOURCES = ["google_reviews", "twitter_x", "complaint_tickets", "app_reviews", "instagram"]

PRODUCT_CATEGORIES = [
    "Electronics", "Clothing", "Beauty", "Home", "Groceries",
]

PRODUCT_NAMES = {
    "Electronics": [
        "ByteWave Tablet 10\"", "SoundMax Earbuds Pro", "VoltCharge Power Bank 20K",
        "SmartView LED 43\"", "PixelShot Action Camera",
    ],
    "Clothing": [
        "Cotton Kurta Set", "Slim Fit Chinos", "Silk Saree Collection",
        "Denim Jacket Classic", "Linen Shirt Premium",
    ],
    "Beauty": [
        "Himalaya Face Wash", "Lakme Foundation SPF30", "Biotique Hair Oil",
        "Mamaearth Vitamin C Serum", "Nivea Body Lotion 400ml",
    ],
    "Home": [
        "Prestige Mixer Grinder", "Milton Casserole Set", "Wipro LED Bulb 12W",
        "Cello Water Bottle 1L", "Pigeon Non-Stick Tawa",
    ],
    "Groceries": [
        "Tata Gold Tea 500g", "Aashirvaad Atta 10kg", "Fortune Sunflower Oil 5L",
        "Amul Butter 500g", "Maggi Noodles Family Pack",
    ],
}

# Pre-generate base sentiment scores per store (some stores have issues)
_BASE_SENTIMENT = {}
for s in STORES:
    _BASE_SENTIMENT[s["store_id"]] = random.randint(55, 92)
# A few stores with known issues
_PROBLEM_STORES = [10, 14, 22, 38]
for sid in _PROBLEM_STORES:
    if sid <= len(STORES):
        _BASE_SENTIMENT[sid] = random.randint(28, 48)


# ── Helper functions ──────────────────────────────────────────

def _generate_source_breakdown(overall_score: int) -> list[dict]:
    """Break down overall sentiment into per-source scores."""
    breakdown = []
    for source in SENTIMENT_SOURCES:
        noise = random.randint(-12, 12)
        score = max(5, min(100, overall_score + noise))
        count = random.randint(8, 250) if source != "complaint_tickets" else random.randint(2, 45)
        breakdown.append({
            "source": source,
            "score": score,
            "review_count": count,
            "trend": random.choice(["improving", "stable", "declining"]),
        })
    return breakdown


def _generate_sample_reviews(store_id: int, sentiment_score: int) -> list[dict]:
    """Generate sample review snippets for a store."""
    positive_reviews = [
        "Great selection of products, staff was very helpful!",
        "Best prices in the area. Will definitely come back.",
        "Clean store, well organized shelves. Found everything I needed.",
        "Love the fresh produce section. Quality is always top-notch.",
        "Quick billing, no long queues. Excellent experience.",
        "Diwali offers were fantastic! Saved a lot on electronics.",
    ]
    negative_reviews = [
        "Waited 20 mins at billing counter. Not enough staff.",
        "Found expired products on the shelf. Very disappointing.",
        "Air conditioning was not working. Uncomfortable shopping experience.",
        "Prices higher than Big Bazaar across the street.",
        "Staff was rude when I asked for help finding products.",
        "Parking is always full. Need better arrangement.",
        "Product quality has declined recently. Not what it used to be.",
        "Online app shows stock available but store is empty.",
    ]
    neutral_reviews = [
        "Average experience. Nothing special but gets the job done.",
        "Decent store. Could improve product variety.",
        "Okay for daily groceries. Not great for electronics.",
    ]

    rng = random.Random(store_id * 1000)
    reviews = []
    num_reviews = rng.randint(4, 8)
    for i in range(num_reviews):
        if sentiment_score >= 70:
            pool = positive_reviews + neutral_reviews
        elif sentiment_score >= 45:
            pool = positive_reviews + negative_reviews + neutral_reviews
        else:
            pool = negative_reviews + neutral_reviews
        text = rng.choice(pool)
        stars = max(1, min(5, round(sentiment_score / 20) + rng.randint(-1, 1)))
        reviews.append({
            "review_id": f"REV-{store_id:03d}-{i:04d}",
            "text": text,
            "stars": stars,
            "source": rng.choice(SENTIMENT_SOURCES),
            "date": (datetime(2026, 3, 3) - timedelta(days=rng.randint(0, 14))).strftime("%Y-%m-%d"),
        })
    return reviews


# ── Public API ────────────────────────────────────────────────

@lru_cache(maxsize=1)
def get_store_sentiment() -> list[dict]:
    """Return sentiment scores for all stores with source breakdowns."""
    rng = random.Random(42)
    results = []
    for store in STORES:
        sid = store["store_id"]
        base = _BASE_SENTIMENT[sid]
        overall = max(5, min(100, base + rng.randint(-5, 5)))
        results.append({
            "store_id": sid,
            "store_name": store["name"],
            "city": store["city"],
            "overall_sentiment": overall,
            "sentiment_label": (
                "excellent" if overall >= 80
                else "good" if overall >= 60
                else "needs_attention" if overall >= 40
                else "critical"
            ),
            "google_rating": round(max(1.0, min(5.0, overall / 20 + rng.uniform(-0.3, 0.3))), 1),
            "total_reviews_30d": rng.randint(80, 650),
            "source_breakdown": _generate_source_breakdown(overall),
            "sample_reviews": _generate_sample_reviews(sid, overall),
            "last_updated": "2026-03-03T08:00:00Z",
        })
    return results


@lru_cache(maxsize=1)
def get_sentiment_timeline() -> list[dict]:
    """Return 30-day sentiment timeline per store.

    Key insight: sentiment declines precede sales drops by ~48 hours.
    """
    rng = random.Random(100)
    timeline = []
    base_date = datetime(2026, 3, 3)

    for store in STORES:
        sid = store["store_id"]
        base = _BASE_SENTIMENT[sid]
        daily_data = []

        for day_offset in range(30):
            date = base_date - timedelta(days=29 - day_offset)

            # Simulate a sentiment dip around day 18-20 for problem stores
            dip = 0
            if sid in _PROBLEM_STORES and 16 <= day_offset <= 22:
                dip = -rng.randint(10, 25)

            # Natural variation
            noise = rng.randint(-6, 6)
            sentiment = max(5, min(100, base + noise + dip))

            # Sales impact lags sentiment by 2 days
            sales_impact = 0.0
            if sid in _PROBLEM_STORES and 18 <= day_offset <= 24:
                sales_impact = -rng.uniform(5.0, 18.0)

            daily_data.append({
                "date": date.strftime("%Y-%m-%d"),
                "sentiment_score": sentiment,
                "review_volume": rng.randint(5, 40),
                "negative_mentions": rng.randint(0, 12) if sentiment < 50 else rng.randint(0, 4),
                "sales_impact_pct": round(sales_impact, 1),
            })

        timeline.append({
            "store_id": sid,
            "store_name": store["name"],
            "city": store["city"],
            "daily_sentiment": daily_data,
        })

    return timeline


@lru_cache(maxsize=1)
def get_product_sentiment() -> list[dict]:
    """Return product-level sentiment indicating which products get negative buzz."""
    rng = random.Random(200)
    results = []
    product_id = 1

    for category, products in PRODUCT_NAMES.items():
        for product_name in products:
            base_score = rng.randint(40, 95)
            mention_count = rng.randint(15, 300)
            negative_pct = max(0, min(80, 100 - base_score + rng.randint(-10, 10)))
            common_complaints = []

            if base_score < 60:
                complaint_pool = [
                    "poor quality", "overpriced compared to Amazon",
                    "defective item received", "not matching description",
                    "better alternatives available at competitor",
                    "frequently out of stock", "packaging damaged",
                    "size/fit issues", "expired product on shelf",
                ]
                common_complaints = rng.sample(complaint_pool, min(3, len(complaint_pool)))

            results.append({
                "product_id": f"PROD-{product_id:04d}",
                "product_name": product_name,
                "category": category,
                "sentiment_score": base_score,
                "sentiment_label": (
                    "positive" if base_score >= 70
                    else "mixed" if base_score >= 50
                    else "negative"
                ),
                "total_mentions": mention_count,
                "positive_pct": max(0, 100 - negative_pct - rng.randint(5, 20)),
                "negative_pct": negative_pct,
                "neutral_pct": rng.randint(5, 20),
                "common_complaints": common_complaints,
                "common_praises": (
                    rng.sample(
                        ["good value", "great quality", "fast delivery", "nice packaging", "durable"],
                        rng.randint(1, 3),
                    )
                    if base_score >= 60
                    else []
                ),
                "trend_7d": rng.choice(["improving", "stable", "declining"]),
            })
            product_id += 1

    return results


@lru_cache(maxsize=1)
def get_sentiment_alerts() -> list[dict]:
    """Generate sentiment-driven alerts for stores needing attention."""
    rng = random.Random(300)
    alerts = []
    alert_id = 1

    alert_templates = [
        {
            "type": "sentiment_drop",
            "severity": "high",
            "template": "Sentiment dropped {drop}% in last 48hrs at {store} ({city})",
            "detail": "Multiple negative reviews about {issue}. Investigate immediately.",
        },
        {
            "type": "negative_spike",
            "severity": "critical",
            "template": "Negative review spike detected for {store} ({city})",
            "detail": "{count} negative reviews in last 24hrs — {issue}.",
        },
        {
            "type": "competitor_mention",
            "severity": "medium",
            "template": "Customers comparing {store} unfavorably with {competitor}",
            "detail": "{count} mentions citing better prices/service at {competitor}.",
        },
        {
            "type": "rating_decline",
            "severity": "medium",
            "template": "Google rating for {store} ({city}) dropped below 3.5",
            "detail": "Rating now {rating}/5.0. Was 4.1 two weeks ago.",
        },
    ]

    issues = [
        "long billing queues", "staff behavior", "product freshness",
        "store cleanliness", "air conditioning failure", "out-of-stock items",
        "parking issues", "price discrepancy vs online",
    ]
    competitors = ["Reliance Fresh", "Big Bazaar", "DMart", "Star Bazaar", "More Supermarket"]

    for store in STORES:
        sid = store["store_id"]
        base = _BASE_SENTIMENT[sid]

        # Generate alerts mainly for low-sentiment stores
        if base < 55 or rng.random() < 0.15:
            template = rng.choice(alert_templates)
            alerts.append({
                "alert_id": f"SENT-{alert_id:04d}",
                "store_id": sid,
                "store_name": store["name"],
                "city": store["city"],
                "type": template["type"],
                "severity": template["severity"],
                "title": template["template"].format(
                    store=store["name"],
                    city=store["city"],
                    drop=rng.randint(12, 35),
                    count=rng.randint(8, 30),
                    competitor=rng.choice(competitors),
                    issue=rng.choice(issues),
                    rating=round(rng.uniform(2.5, 3.4), 1),
                ),
                "detail": template["detail"].format(
                    issue=rng.choice(issues),
                    count=rng.randint(5, 25),
                    competitor=rng.choice(competitors),
                    rating=round(rng.uniform(2.5, 3.4), 1),
                ),
                "created_at": (
                    datetime(2026, 3, 3)
                    - timedelta(hours=rng.randint(1, 72))
                ).isoformat() + "Z",
                "resolved": rng.random() < 0.2,
            })
            alert_id += 1

    # Sort by severity
    severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    alerts.sort(key=lambda a: severity_order.get(a["severity"], 99))
    return alerts


@lru_cache(maxsize=1)
def get_sentiment_correlations() -> dict:
    """Return correlation analysis between sentiment and sales performance.

    Key finding: Store sentiment declines ~48hrs before measurable sales impact.
    """
    rng = random.Random(400)

    # Per-store correlation data
    store_correlations = []
    for store in STORES:
        sid = store["store_id"]
        base = _BASE_SENTIMENT[sid]
        # Stronger correlation for problem stores
        correlation = (
            round(rng.uniform(-0.78, -0.55), 2)
            if sid in _PROBLEM_STORES
            else round(rng.uniform(-0.45, -0.15), 2)
        )
        lag_hours = rng.choice([24, 36, 48, 48, 48, 72])  # Most commonly 48hrs

        store_correlations.append({
            "store_id": sid,
            "store_name": store["name"],
            "city": store["city"],
            "sentiment_sales_correlation": correlation,
            "lag_hours": lag_hours,
            "estimated_revenue_impact_inr": round(
                abs(correlation) * rng.uniform(15000, 85000), 0
            ),
        })

    # Aggregate insight
    avg_lag = sum(sc["lag_hours"] for sc in store_correlations) / len(store_correlations)
    avg_corr = sum(sc["sentiment_sales_correlation"] for sc in store_correlations) / len(store_correlations)

    return {
        "summary": {
            "headline": "Store sentiment declined 48hrs before sales impact",
            "average_correlation": round(avg_corr, 2),
            "average_lag_hours": round(avg_lag, 1),
            "strongest_leading_indicator": "complaint_tickets",
            "weakest_leading_indicator": "instagram",
            "total_stores_analyzed": len(STORES),
            "stores_with_strong_correlation": sum(
                1 for sc in store_correlations
                if abs(sc["sentiment_sales_correlation"]) > 0.5
            ),
        },
        "insight": (
            f"Across {len(STORES)} stores, sentiment scores show a {round(abs(avg_corr), 2)} "
            f"negative correlation with next-period sales. On average, a sentiment decline "
            f"precedes sales impact by {round(avg_lag, 0):.0f} hours. "
            f"Complaint ticket volume is the strongest early warning signal."
        ),
        "store_correlations": sorted(
            store_correlations,
            key=lambda x: x["sentiment_sales_correlation"],
        ),
        "recommendations": [
            "Prioritize complaint resolution within 12 hours to prevent sales impact",
            "Deploy additional staff to stores with sentiment score below 45",
            "Set up real-time Google rating monitoring for all stores",
            "Investigate root cause at Pune stores #10 and #14 — persistent low sentiment",
            "Cross-train staff from high-sentiment stores to assist low-performing locations",
        ],
    }

"""Competitor Intelligence Service.

Tracks competitor store locations, pricing signals, promotional activity,
and generates proximity-based alerts for own-store network across India.
"""

import random
import math
from datetime import datetime, timedelta
from functools import lru_cache

# ── Seed for reproducibility ─────────────────────────────────
random.seed(42)

# ── City coordinates (approximate centre) ────────────────────

CITY_COORDS = {
    "Mumbai":     (19.0760, 72.8777),
    "Delhi":      (28.7041, 77.1025),
    "Pune":       (18.5204, 73.8567),
    "Bangalore":  (12.9716, 77.5946),
    "Hyderabad":  (17.3850, 78.4867),
    "Chennai":    (13.0827, 80.2707),
    "Kolkata":    (22.5726, 88.3639),
    "Ahmedabad":  (23.0225, 72.5714),
    "Jaipur":     (26.9124, 75.7873),
    "Lucknow":    (26.8467, 80.9462),
    "Kochi":      (9.9312,  76.2673),
    "Chandigarh": (30.7333, 76.7794),
    "Indore":     (22.7196, 75.8577),
    "Nagpur":     (21.1458, 79.0882),
    "Vizag":      (17.6868, 83.2185),
    "Coimbatore": (11.0168, 76.9558),
    "Bhopal":     (23.2599, 77.4126),
    "Surat":      (21.1702, 72.8311),
    "Vadodara":   (22.3072, 73.1812),
    "Noida":      (28.5355, 77.3910),
    "Gurgaon":    (28.4595, 77.0266),
    "Thane":      (19.2183, 72.9781),
    "Navi Mumbai": (19.0330, 73.0297),
    "Nashik":     (19.9975, 73.7898),
}

# ── Own store definitions (50 stores) ────────────────────────

_OWN_STORE_CITIES = [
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
    "Gurgaon", "Gurgaon",
    "Thane",
    "Navi Mumbai",
    "Nashik",
]


def _jitter(base: float, spread: float = 0.02) -> float:
    """Add small random offset to coordinate."""
    return base + random.uniform(-spread, spread)


def _build_own_stores() -> list[dict]:
    """Build the list of 50 own FreshMart stores."""
    rng = random.Random(1001)
    stores = []
    for i, city in enumerate(_OWN_STORE_CITIES, start=1):
        lat, lng = CITY_COORDS[city]
        stores.append({
            "store_id": i,
            "name": f"FreshMart #{i:03d}",
            "city": city,
            "lat": round(_jitter(lat, 0.025), 6),
            "lng": round(_jitter(lng, 0.025), 6),
            "type": "own",
            "brand": "FreshMart",
            "format": rng.choice(["hypermarket", "supermarket", "express"]),
            "monthly_revenue_inr": round(rng.uniform(1200000, 8500000), 0),
        })
    return stores


OWN_STORES = _build_own_stores()

# ── Competitor store definitions (30 competitors) ────────────

COMPETITOR_BRANDS = [
    {"brand": "Reliance Trends",  "count": 6},
    {"brand": "Shoppers Stop",    "count": 4},
    {"brand": "Lifestyle",        "count": 4},
    {"brand": "Westside",         "count": 4},
    {"brand": "Max Fashion",      "count": 4},
    {"brand": "Zara",             "count": 4},
    {"brand": "H&M",              "count": 4},
]


def _build_competitor_stores() -> list[dict]:
    """Build 30 competitor stores positioned near our stores."""
    rng = random.Random(2002)
    competitors = []
    comp_id = 1

    # Distribute competitors near own stores
    own_cities = list(set(s["city"] for s in OWN_STORES))

    for brand_info in COMPETITOR_BRANDS:
        brand = brand_info["brand"]
        count = brand_info["count"]
        for _ in range(count):
            # Pick a city where we have stores (competitors cluster near us)
            city = rng.choice(own_cities)
            base_lat, base_lng = CITY_COORDS[city]
            # Position within 1-8 km of city centre (approx 0.01-0.07 degrees)
            offset_lat = rng.uniform(-0.05, 0.05)
            offset_lng = rng.uniform(-0.05, 0.05)

            competitors.append({
                "store_id": f"COMP-{comp_id:03d}",
                "name": f"{brand} - {city} {rng.choice(['Mall', 'Central', 'Plaza', 'Hub', 'Square'])}",
                "city": city,
                "lat": round(base_lat + offset_lat, 6),
                "lng": round(base_lng + offset_lng, 6),
                "type": "competitor",
                "brand": brand,
                "format": rng.choice(["department_store", "specialty", "fast_fashion", "value"]),
                "estimated_footfall": rng.randint(200, 2500),
            })
            comp_id += 1

    return competitors


COMPETITOR_STORES = _build_competitor_stores()

# ── Distance calculation ──────────────────────────────────────

def _haversine_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    """Calculate distance between two lat/lng points in kilometres."""
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlng = math.radians(lng2 - lng1)
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlng / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c


# ── Public API ────────────────────────────────────────────────

@lru_cache(maxsize=1)
def get_own_stores_map() -> list[dict]:
    """Return all 50 own stores with location data for map rendering."""
    return OWN_STORES


@lru_cache(maxsize=1)
def get_competitor_stores() -> list[dict]:
    """Return all 30 competitor stores with location and brand data."""
    return COMPETITOR_STORES


@lru_cache(maxsize=1)
def get_price_signals() -> list[dict]:
    """Return competitor price movement signals on similar products."""
    rng = random.Random(3003)
    signals = []
    signal_id = 1

    product_pairs = [
        ("ByteWave Tablet 10\"", "Electronics", 12999),
        ("Cotton Kurta Set", "Clothing", 1499),
        ("Silk Saree Collection", "Clothing", 4999),
        ("Himalaya Face Wash", "Beauty", 199),
        ("Lakme Foundation SPF30", "Beauty", 599),
        ("Prestige Mixer Grinder", "Home", 3499),
        ("Tata Gold Tea 500g", "Groceries", 299),
        ("Aashirvaad Atta 10kg", "Groceries", 449),
        ("SoundMax Earbuds Pro", "Electronics", 2999),
        ("Denim Jacket Classic", "Clothing", 2199),
        ("Milton Casserole Set", "Home", 899),
        ("Fortune Sunflower Oil 5L", "Groceries", 649),
        ("Mamaearth Vitamin C Serum", "Beauty", 549),
        ("SmartView LED 43\"", "Electronics", 24999),
        ("Linen Shirt Premium", "Clothing", 1799),
    ]

    for product_name, category, our_price in product_pairs:
        comp_brand = rng.choice(
            ["Reliance Trends", "Shoppers Stop", "Lifestyle", "DMart", "Big Bazaar",
             "Amazon", "Flipkart", "Myntra"]
        )
        change_type = rng.choice(["price_drop", "price_drop", "price_increase", "new_offer"])
        change_pct = rng.uniform(3, 22) if change_type == "price_drop" else rng.uniform(2, 15)
        comp_price = (
            round(our_price * (1 - change_pct / 100))
            if change_type == "price_drop"
            else round(our_price * (1 + change_pct / 100))
        )

        signals.append({
            "signal_id": f"PRICE-{signal_id:04d}",
            "product_name": product_name,
            "category": category,
            "our_price_inr": our_price,
            "competitor_brand": comp_brand,
            "competitor_price_inr": comp_price,
            "change_type": change_type,
            "change_pct": round(change_pct, 1),
            "price_gap_inr": our_price - comp_price,
            "price_gap_pct": round((our_price - comp_price) / our_price * 100, 1),
            "impact_estimate": rng.choice(["low", "medium", "high"]),
            "detected_at": (
                datetime(2026, 3, 3) - timedelta(hours=rng.randint(1, 96))
            ).isoformat() + "Z",
            "recommendation": (
                f"Consider matching {comp_brand}'s price to retain market share"
                if change_type == "price_drop" and change_pct > 10
                else "Monitor — price difference within acceptable range"
                if change_pct < 8
                else f"Opportunity to increase margin — {comp_brand} raised price"
                if change_type == "price_increase"
                else "Evaluate promotional counter-offer"
            ),
        })
        signal_id += 1

    return signals


@lru_cache(maxsize=1)
def get_competitor_alerts() -> list[dict]:
    """Generate proximity-based competitor activity alerts."""
    rng = random.Random(4004)
    alerts = []
    alert_id = 1

    activity_types = [
        {
            "type": "new_store_opening",
            "severity": "high",
            "template": "{brand} opening new store in {city} within {distance:.1f}km of {our_store}",
        },
        {
            "type": "flash_sale",
            "severity": "medium",
            "template": "{brand} running flash sale in {city} — up to {discount}% off {category}",
        },
        {
            "type": "price_undercut",
            "severity": "high",
            "template": "{brand} in {city} undercut our {category} prices by {discount}%",
        },
        {
            "type": "loyalty_campaign",
            "severity": "medium",
            "template": "{brand} launched aggressive loyalty program in {city}",
        },
        {
            "type": "expansion",
            "severity": "low",
            "template": "{brand} expanding floor space at {city} location near {our_store}",
        },
        {
            "type": "marketing_blitz",
            "severity": "medium",
            "template": "{brand} running heavy social media campaign targeting {city} customers",
        },
    ]

    categories = ["Electronics", "Clothing", "Beauty", "Home", "Groceries"]

    for comp in COMPETITOR_STORES:
        # Find nearest own store
        nearest_own = None
        min_dist = float("inf")
        for own in OWN_STORES:
            dist = _haversine_km(own["lat"], own["lng"], comp["lat"], comp["lng"])
            if dist < min_dist:
                min_dist = dist
                nearest_own = own

        # Generate alert if within 5km
        if min_dist <= 5.0 and rng.random() < 0.6:
            activity = rng.choice(activity_types)
            alerts.append({
                "alert_id": f"COMP-ALERT-{alert_id:04d}",
                "competitor_store_id": comp["store_id"],
                "competitor_brand": comp["brand"],
                "competitor_name": comp["name"],
                "city": comp["city"],
                "nearest_own_store_id": nearest_own["store_id"],
                "nearest_own_store": nearest_own["name"],
                "distance_km": round(min_dist, 1),
                "activity_type": activity["type"],
                "severity": activity["severity"],
                "title": activity["template"].format(
                    brand=comp["brand"],
                    city=comp["city"],
                    distance=min_dist,
                    our_store=nearest_own["name"],
                    discount=rng.randint(10, 50),
                    category=rng.choice(categories),
                ),
                "detected_at": (
                    datetime(2026, 3, 3) - timedelta(hours=rng.randint(1, 120))
                ).isoformat() + "Z",
                "action_required": activity["severity"] in ("high", "critical"),
            })
            alert_id += 1

    # Sort by severity then distance
    severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    alerts.sort(key=lambda a: (severity_order.get(a["severity"], 99), a["distance_km"]))
    return alerts


@lru_cache(maxsize=1)
def get_competitive_landscape() -> dict:
    """Return high-level competitive landscape analysis."""
    rng = random.Random(5005)

    # Brand market presence
    brand_presence = {}
    for comp in COMPETITOR_STORES:
        brand = comp["brand"]
        if brand not in brand_presence:
            brand_presence[brand] = {"store_count": 0, "cities": set()}
        brand_presence[brand]["store_count"] += 1
        brand_presence[brand]["cities"].add(comp["city"])

    brand_summary = []
    for brand, info in brand_presence.items():
        brand_summary.append({
            "brand": brand,
            "store_count": info["store_count"],
            "city_count": len(info["cities"]),
            "cities": sorted(info["cities"]),
            "threat_level": (
                "high" if info["store_count"] >= 5
                else "medium" if info["store_count"] >= 3
                else "low"
            ),
            "avg_price_index": round(rng.uniform(85, 115), 1),  # 100 = same as ours
            "estimated_market_share_pct": round(rng.uniform(3, 18), 1),
        })
    brand_summary.sort(key=lambda b: -b["store_count"])

    # City-level competitive density
    city_density = {}
    for comp in COMPETITOR_STORES:
        city = comp["city"]
        city_density[city] = city_density.get(city, 0) + 1

    own_city_count = {}
    for own in OWN_STORES:
        city = own["city"]
        own_city_count[city] = own_city_count.get(city, 0) + 1

    city_analysis = []
    for city in sorted(set(list(city_density.keys()) + list(own_city_count.keys()))):
        own_count = own_city_count.get(city, 0)
        comp_count = city_density.get(city, 0)
        city_analysis.append({
            "city": city,
            "own_stores": own_count,
            "competitor_stores": comp_count,
            "competitive_intensity": (
                "high" if comp_count >= 4
                else "medium" if comp_count >= 2
                else "low"
            ),
            "market_position": (
                "dominant" if own_count > comp_count * 2
                else "strong" if own_count > comp_count
                else "contested" if own_count == comp_count
                else "underrepresented"
            ),
        })

    return {
        "summary": {
            "total_own_stores": len(OWN_STORES),
            "total_competitor_stores": len(COMPETITOR_STORES),
            "competitor_brands_tracked": len(brand_presence),
            "cities_with_competition": len(city_density),
            "avg_competitors_per_city": round(
                len(COMPETITOR_STORES) / max(len(city_density), 1), 1
            ),
            "our_estimated_market_share_pct": round(rng.uniform(12, 22), 1),
        },
        "brand_analysis": brand_summary,
        "city_analysis": city_analysis,
        "strategic_insights": [
            "Reliance Trends is the most aggressive competitor with 6 stores in overlapping cities",
            "Mumbai and Pune are the most contested markets — consider defensive pricing",
            "H&M and Zara focus on premium segments; limited direct competition in value segment",
            "Ahmedabad and Jaipur have low competitive density — expansion opportunity",
            "Competitor price index averages 97.3 vs our baseline 100 — slight price disadvantage",
        ],
    }

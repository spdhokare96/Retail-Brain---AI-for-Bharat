"""Shelf / Planogram Intelligence Service.

Simulates planogram compliance monitoring, shelf gap detection, and
revenue-loss estimation across stores. Provides mock shelf-image analysis
without requiring actual computer vision infrastructure.
"""

import random
from datetime import datetime, timedelta
from functools import lru_cache

# ── Seed for reproducibility ─────────────────────────────────
random.seed(42)

# ── Constants ─────────────────────────────────────────────────

STORE_IDS = list(range(1, 51))  # 50 stores

FIXTURE_TYPES = [
    "gondola_end", "wall_unit", "chiller", "freezer", "checkout_counter",
    "promotional_island", "aisle_shelf", "pegboard",
]

ZONE_TEMPLATES = [
    {"zone_name": "Front Entrance Display",       "fixture_type": "promotional_island", "category": "Promotions"},
    {"zone_name": "Grocery Aisle A",               "fixture_type": "aisle_shelf",        "category": "Groceries"},
    {"zone_name": "Grocery Aisle B",               "fixture_type": "aisle_shelf",        "category": "Groceries"},
    {"zone_name": "Snacks & Beverages",            "fixture_type": "gondola_end",        "category": "Groceries"},
    {"zone_name": "Fresh Produce Chiller",         "fixture_type": "chiller",            "category": "Groceries"},
    {"zone_name": "Dairy & Frozen",                "fixture_type": "freezer",            "category": "Groceries"},
    {"zone_name": "Electronics Wall",              "fixture_type": "wall_unit",          "category": "Electronics"},
    {"zone_name": "Electronics Accessories",       "fixture_type": "pegboard",           "category": "Electronics"},
    {"zone_name": "Beauty & Personal Care",        "fixture_type": "wall_unit",          "category": "Beauty"},
    {"zone_name": "Skincare Premium Shelf",        "fixture_type": "aisle_shelf",        "category": "Beauty"},
    {"zone_name": "Men's Clothing Rack",           "fixture_type": "wall_unit",          "category": "Clothing"},
    {"zone_name": "Women's Ethnic Wear",           "fixture_type": "wall_unit",          "category": "Clothing"},
    {"zone_name": "Home & Kitchen",                "fixture_type": "aisle_shelf",        "category": "Home"},
    {"zone_name": "Cookware Display",              "fixture_type": "gondola_end",        "category": "Home"},
    {"zone_name": "Checkout Impulse Zone",         "fixture_type": "checkout_counter",   "category": "Impulse"},
]

EXPECTED_PRODUCTS = {
    "Groceries": [
        "Tata Gold Tea 500g", "Aashirvaad Atta 10kg", "Fortune Sunflower Oil 5L",
        "Amul Butter 500g", "Maggi Noodles Family Pack", "Parle-G Biscuits",
        "Haldiram Namkeen 400g", "Britannia Bread", "Nescafe Classic 200g",
        "Surf Excel 2kg",
    ],
    "Electronics": [
        "ByteWave Tablet 10\"", "SoundMax Earbuds Pro", "VoltCharge Power Bank 20K",
        "SmartView LED 43\"", "PixelShot Action Camera", "USB-C Cable 1.5m",
    ],
    "Beauty": [
        "Himalaya Face Wash", "Lakme Foundation SPF30", "Biotique Hair Oil",
        "Mamaearth Vitamin C Serum", "Nivea Body Lotion 400ml", "Dove Shampoo 650ml",
    ],
    "Clothing": [
        "Cotton Kurta Set", "Slim Fit Chinos", "Silk Saree Collection",
        "Denim Jacket Classic", "Linen Shirt Premium",
    ],
    "Home": [
        "Prestige Mixer Grinder", "Milton Casserole Set", "Wipro LED Bulb 12W",
        "Cello Water Bottle 1L", "Pigeon Non-Stick Tawa",
    ],
    "Promotions": [
        "Diwali Combo Pack", "Festival Offer Bundle", "Clearance Items",
    ],
    "Impulse": [
        "5 Star Chocolate", "Mentos Roll", "Pulse Candy", "Bisleri 500ml",
    ],
}

# Revenue per product per day (approx, INR)
_REVENUE_PER_PRODUCT_DAY = {
    "Groceries": 850,
    "Electronics": 4200,
    "Beauty": 1100,
    "Clothing": 2800,
    "Home": 1500,
    "Promotions": 2000,
    "Impulse": 350,
}

# ── Helpers ───────────────────────────────────────────────────

def _generate_zone_data(store_id: int, zone_template: dict, zone_index: int) -> dict:
    """Generate planogram data for a single shelf zone in a store."""
    rng = random.Random(store_id * 1000 + zone_index)

    category = zone_template["category"]
    expected = EXPECTED_PRODUCTS.get(category, [])
    num_expected = len(expected)

    # Determine fill rate (most zones are well-stocked, some have gaps)
    if rng.random() < 0.25:
        # This zone has notable gaps
        fill_rate = rng.uniform(0.45, 0.80)
    elif rng.random() < 0.10:
        # Critical gap
        fill_rate = rng.uniform(0.15, 0.45)
    else:
        fill_rate = rng.uniform(0.85, 1.0)

    num_actual = max(0, int(num_expected * fill_rate))
    actual_products = rng.sample(expected, min(num_actual, len(expected)))
    missing_products = [p for p in expected if p not in actual_products]

    # Revenue loss from gaps
    daily_revenue_per_product = _REVENUE_PER_PRODUCT_DAY.get(category, 500)
    gap_count = num_expected - num_actual
    revenue_loss_daily = gap_count * daily_revenue_per_product
    revenue_loss_weekly = revenue_loss_daily * 7

    # Compliance status
    compliance = "compliant" if fill_rate >= 0.90 else "partial" if fill_rate >= 0.65 else "non_compliant"

    return {
        "zone_id": f"ZONE-{store_id:03d}-{zone_index:02d}",
        "store_id": store_id,
        "zone_name": zone_template["zone_name"],
        "fixture_type": zone_template["fixture_type"],
        "category": category,
        "expected_products": expected,
        "actual_products": actual_products,
        "missing_products": missing_products,
        "expected_count": num_expected,
        "actual_count": num_actual,
        "fill_rate": round(fill_rate, 2),
        "compliance_status": compliance,
        "revenue_loss_daily_inr": round(revenue_loss_daily, 0),
        "revenue_loss_weekly_inr": round(revenue_loss_weekly, 0),
        "last_audit": (
            datetime(2026, 3, 3) - timedelta(hours=rng.randint(1, 48))
        ).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "issues": (
            [rng.choice([
                "product misplaced from adjacent zone",
                "shelf label missing",
                "price tag outdated",
                "promotional signage not displayed",
                "facing not maintained",
                "damaged packaging visible",
                "expired stock detected",
            ]) for _ in range(rng.randint(1, 3))]
            if fill_rate < 0.85 else []
        ),
    }


# ── Public API ────────────────────────────────────────────────

def get_planogram_status(store_id: int = None) -> list[dict]:
    """Return planogram status for all zones in a store or all stores.

    Args:
        store_id: Filter by specific store. None returns all stores.
    """
    results = []
    stores_to_check = [store_id] if store_id else STORE_IDS

    for sid in stores_to_check:
        for i, zone_template in enumerate(ZONE_TEMPLATES):
            results.append(_generate_zone_data(sid, zone_template, i))

    return results


def get_shelf_gaps(store_id: int = None, min_revenue_loss: float = 0) -> list[dict]:
    """Return identified shelf gaps with revenue loss estimates.

    Args:
        store_id: Filter by specific store. None returns all stores.
        min_revenue_loss: Minimum daily revenue loss to include (INR).
    """
    all_zones = get_planogram_status(store_id)

    gaps = []
    for zone in all_zones:
        if zone["fill_rate"] < 0.95 and zone["revenue_loss_daily_inr"] >= min_revenue_loss:
            for product in zone["missing_products"]:
                daily_loss = _REVENUE_PER_PRODUCT_DAY.get(zone["category"], 500)
                gaps.append({
                    "gap_id": f"GAP-{zone['store_id']:03d}-{len(gaps):04d}",
                    "store_id": zone["store_id"],
                    "zone_id": zone["zone_id"],
                    "zone_name": zone["zone_name"],
                    "category": zone["category"],
                    "missing_product": product,
                    "fixture_type": zone["fixture_type"],
                    "estimated_revenue_loss_daily_inr": daily_loss,
                    "estimated_revenue_loss_weekly_inr": daily_loss * 7,
                    "priority": (
                        "critical" if daily_loss >= 2000
                        else "high" if daily_loss >= 1000
                        else "medium"
                    ),
                    "suggested_action": (
                        "Restock immediately from backroom inventory"
                        if zone["fill_rate"] < 0.50
                        else "Schedule restocking in next shift"
                        if zone["fill_rate"] < 0.75
                        else "Add to next replenishment cycle"
                    ),
                    "detected_at": zone["last_audit"],
                })

    # Sort by revenue loss descending
    gaps.sort(key=lambda g: -g["estimated_revenue_loss_daily_inr"])
    return gaps


@lru_cache(maxsize=1)
def get_compliance_scores() -> list[dict]:
    """Return overall planogram compliance score per store."""
    results = []

    for sid in STORE_IDS:
        zones = get_planogram_status(sid)
        total_fill = sum(z["fill_rate"] for z in zones)
        avg_fill = total_fill / len(zones) if zones else 0
        compliant_zones = sum(1 for z in zones if z["compliance_status"] == "compliant")
        non_compliant_zones = sum(1 for z in zones if z["compliance_status"] == "non_compliant")
        total_revenue_loss = sum(z["revenue_loss_daily_inr"] for z in zones)

        compliance_score = round(avg_fill * 100, 1)
        results.append({
            "store_id": sid,
            "store_name": f"FreshMart #{sid:03d}",
            "compliance_score": compliance_score,
            "compliance_grade": (
                "A" if compliance_score >= 90
                else "B" if compliance_score >= 75
                else "C" if compliance_score >= 60
                else "D"
            ),
            "total_zones": len(zones),
            "compliant_zones": compliant_zones,
            "partial_zones": len(zones) - compliant_zones - non_compliant_zones,
            "non_compliant_zones": non_compliant_zones,
            "avg_fill_rate": round(avg_fill, 2),
            "total_revenue_loss_daily_inr": round(total_revenue_loss, 0),
            "total_revenue_loss_weekly_inr": round(total_revenue_loss * 7, 0),
            "worst_zone": min(zones, key=lambda z: z["fill_rate"])["zone_name"] if zones else None,
            "last_full_audit": (
                datetime(2026, 3, 3) - timedelta(hours=random.Random(sid).randint(2, 72))
            ).strftime("%Y-%m-%dT%H:%M:%SZ"),
        })

    results.sort(key=lambda r: r["compliance_score"])
    return results


def analyze_shelf_image(image_data: str = None) -> dict:
    """Analyze a shelf image and return mock planogram compliance results.

    In production this would use a vision model. Currently returns
    realistic mock analysis data.

    Args:
        image_data: Base64-encoded image data (ignored in mock mode).
    """
    rng = random.Random(hash(str(image_data)) if image_data else 7777)

    num_products_detected = rng.randint(15, 45)
    num_expected = rng.randint(num_products_detected, num_products_detected + 12)
    fill_rate = num_products_detected / num_expected
    num_misplaced = rng.randint(0, 5)
    num_facing_issues = rng.randint(0, 8)

    categories_detected = rng.sample(
        ["Groceries", "Beauty", "Electronics", "Home", "Clothing", "Impulse"],
        rng.randint(2, 4),
    )

    gap_locations = []
    for i in range(num_expected - num_products_detected):
        gap_locations.append({
            "shelf_level": rng.choice(["top", "eye_level", "mid", "bottom"]),
            "position": rng.choice(["left", "center", "right"]),
            "estimated_product": rng.choice([
                "Tata Gold Tea 500g", "Maggi Noodles", "Amul Butter",
                "Himalaya Face Wash", "Nivea Lotion", "Parle-G Biscuits",
            ]),
            "confidence": round(rng.uniform(0.65, 0.95), 2),
        })

    return {
        "analysis_id": f"IMG-{rng.randint(10000, 99999)}",
        "status": "completed",
        "processing_time_ms": rng.randint(800, 3500),
        "model_version": "shelf-vision-v2.1-mock",
        "results": {
            "products_detected": num_products_detected,
            "products_expected": num_expected,
            "fill_rate": round(fill_rate, 2),
            "compliance_score": round(fill_rate * 100, 1),
            "gaps_detected": len(gap_locations),
            "misplaced_products": num_misplaced,
            "facing_issues": num_facing_issues,
            "categories_detected": categories_detected,
            "gap_locations": gap_locations,
            "pricing_issues": rng.randint(0, 3),
            "shelf_condition": rng.choice(["good", "good", "fair", "needs_attention"]),
        },
        "revenue_impact": {
            "estimated_daily_loss_inr": round(
                len(gap_locations) * rng.uniform(400, 1800), 0
            ),
            "estimated_weekly_loss_inr": round(
                len(gap_locations) * rng.uniform(400, 1800) * 7, 0
            ),
        },
        "recommendations": [
            rec for rec in [
                "Restock empty slots at eye-level — highest revenue zone"
                if any(g["shelf_level"] == "eye_level" for g in gap_locations) else None,
                f"Fix {num_misplaced} misplaced products to improve customer findability"
                if num_misplaced > 0 else None,
                f"Address {num_facing_issues} facing issues for better shelf presentation"
                if num_facing_issues > 0 else None,
                "Schedule full planogram reset during next off-peak hours"
                if fill_rate < 0.70 else None,
                "Overall compliance acceptable — maintain current restocking cadence"
                if fill_rate >= 0.85 else None,
            ]
            if rec is not None
        ],
        "analyzed_at": datetime(2026, 3, 3).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }

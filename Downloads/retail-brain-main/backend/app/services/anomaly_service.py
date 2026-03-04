"""Anomaly & Innovative Features Service.

Provides demand anomaly detection, dead inventory early warning,
promotion ROI prediction, store fatigue indexing, and weather-aware
demand forecasting — all with realistic mock Indian retail data.
"""

import random
import math
from datetime import datetime, timedelta
from functools import lru_cache

# ── Seed for reproducibility ─────────────────────────────────
random.seed(42)

# ── Constants ─────────────────────────────────────────────────

STORE_CITIES = {
    1: "Mumbai", 2: "Mumbai", 3: "Mumbai", 4: "Mumbai", 5: "Mumbai",
    6: "Delhi", 7: "Delhi", 8: "Delhi", 9: "Delhi",
    10: "Pune", 11: "Pune", 12: "Pune", 13: "Pune", 14: "Pune", 15: "Pune",
    16: "Bangalore", 17: "Bangalore", 18: "Bangalore", 19: "Bangalore",
    20: "Hyderabad", 21: "Hyderabad", 22: "Hyderabad",
    23: "Chennai", 24: "Chennai", 25: "Chennai",
    26: "Kolkata", 27: "Kolkata",
    28: "Ahmedabad", 29: "Ahmedabad",
    30: "Jaipur", 31: "Jaipur",
    32: "Lucknow", 33: "Lucknow",
    34: "Kochi", 35: "Kochi",
    36: "Chandigarh", 37: "Indore", 38: "Nagpur", 39: "Vizag",
    40: "Coimbatore", 41: "Bhopal", 42: "Surat", 43: "Vadodara",
    44: "Noida", 45: "Gurgaon", 46: "Gurgaon",
    47: "Thane", 48: "Navi Mumbai", 49: "Nashik", 50: "Pune",
}

PRODUCT_CATALOG = [
    {"id": "PROD-0001", "name": "ByteWave Tablet 10\"",       "category": "Electronics", "base_price": 12999, "cost": 9800},
    {"id": "PROD-0002", "name": "SoundMax Earbuds Pro",       "category": "Electronics", "base_price": 2999,  "cost": 1800},
    {"id": "PROD-0003", "name": "VoltCharge Power Bank 20K",  "category": "Electronics", "base_price": 1499,  "cost": 950},
    {"id": "PROD-0004", "name": "SmartView LED 43\"",         "category": "Electronics", "base_price": 24999, "cost": 18500},
    {"id": "PROD-0005", "name": "PixelShot Action Camera",    "category": "Electronics", "base_price": 8999,  "cost": 6200},
    {"id": "PROD-0006", "name": "Cotton Kurta Set",           "category": "Clothing",    "base_price": 1499,  "cost": 650},
    {"id": "PROD-0007", "name": "Slim Fit Chinos",            "category": "Clothing",    "base_price": 1299,  "cost": 580},
    {"id": "PROD-0008", "name": "Silk Saree Collection",      "category": "Clothing",    "base_price": 4999,  "cost": 2200},
    {"id": "PROD-0009", "name": "Denim Jacket Classic",       "category": "Clothing",    "base_price": 2199,  "cost": 980},
    {"id": "PROD-0010", "name": "Linen Shirt Premium",        "category": "Clothing",    "base_price": 1799,  "cost": 750},
    {"id": "PROD-0011", "name": "Himalaya Face Wash",         "category": "Beauty",      "base_price": 199,   "cost": 110},
    {"id": "PROD-0012", "name": "Lakme Foundation SPF30",     "category": "Beauty",      "base_price": 599,   "cost": 320},
    {"id": "PROD-0013", "name": "Biotique Hair Oil",          "category": "Beauty",      "base_price": 299,   "cost": 160},
    {"id": "PROD-0014", "name": "Mamaearth Vitamin C Serum",  "category": "Beauty",      "base_price": 549,   "cost": 280},
    {"id": "PROD-0015", "name": "Nivea Body Lotion 400ml",    "category": "Beauty",      "base_price": 349,   "cost": 200},
    {"id": "PROD-0016", "name": "Prestige Mixer Grinder",     "category": "Home",        "base_price": 3499,  "cost": 2400},
    {"id": "PROD-0017", "name": "Milton Casserole Set",       "category": "Home",        "base_price": 899,   "cost": 480},
    {"id": "PROD-0018", "name": "Wipro LED Bulb 12W",         "category": "Home",        "base_price": 149,   "cost": 75},
    {"id": "PROD-0019", "name": "Cello Water Bottle 1L",      "category": "Home",        "base_price": 299,   "cost": 130},
    {"id": "PROD-0020", "name": "Pigeon Non-Stick Tawa",      "category": "Home",        "base_price": 599,   "cost": 320},
    {"id": "PROD-0021", "name": "Tata Gold Tea 500g",         "category": "Groceries",   "base_price": 299,   "cost": 220},
    {"id": "PROD-0022", "name": "Aashirvaad Atta 10kg",       "category": "Groceries",   "base_price": 449,   "cost": 360},
    {"id": "PROD-0023", "name": "Fortune Sunflower Oil 5L",   "category": "Groceries",   "base_price": 649,   "cost": 520},
    {"id": "PROD-0024", "name": "Amul Butter 500g",           "category": "Groceries",   "base_price": 275,   "cost": 225},
    {"id": "PROD-0025", "name": "Maggi Noodles Family Pack",  "category": "Groceries",   "base_price": 120,   "cost": 88},
]

WEATHER_CONDITIONS = ["sunny", "partly_cloudy", "cloudy", "light_rain", "heavy_rain", "thunderstorm", "hot", "cold"]

CATEGORIES = ["Electronics", "Clothing", "Beauty", "Home", "Groceries"]


# ── Demand Anomaly Detection ─────────────────────────────────

@lru_cache(maxsize=1)
def get_demand_anomalies() -> list[dict]:
    """Detect products with unusual sales patterns (spikes or drops).

    Uses simulated z-score analysis to flag products deviating from
    their 30-day rolling average by more than 2 standard deviations.
    """
    rng = random.Random(1111)
    anomalies = []
    anomaly_id = 1

    for product in PRODUCT_CATALOG:
        # Normal daily sales baseline
        avg_daily_sales = rng.randint(15, 200)
        std_dev = avg_daily_sales * rng.uniform(0.15, 0.35)

        # ~30% of products have anomalies
        if rng.random() < 0.30:
            is_spike = rng.random() < 0.55
            z_score = rng.uniform(2.1, 4.5) if is_spike else rng.uniform(-4.5, -2.1)
            actual_sales = round(avg_daily_sales + z_score * std_dev)
            actual_sales = max(0, actual_sales)

            deviation_pct = round((actual_sales - avg_daily_sales) / avg_daily_sales * 100, 1)

            # Determine likely cause
            if is_spike:
                causes = [
                    "Viral social media mention driving demand",
                    "Competitor out-of-stock redirecting customers to us",
                    "Festival season pre-buying pattern",
                    "Flash sale traffic spillover to non-promoted items",
                    "Seasonal demand surge — earlier than forecasted",
                    "New residential area nearby increasing catchment",
                ]
            else:
                causes = [
                    "Competitor running aggressive promotion on same product",
                    "Quality complaint trending on social media",
                    "Substitute product launched by competitor",
                    "Price sensitivity — recent price increase rejected by customers",
                    "Supply chain issue causing visible empty shelves",
                    "Local event/road closure reducing store footfall",
                ]

            affected_stores = rng.sample(
                list(STORE_CITIES.keys()),
                rng.randint(2, min(12, len(STORE_CITIES))),
            )

            revenue_impact = round(
                abs(actual_sales - avg_daily_sales) * product["base_price"] * 0.001,
                0,
            )

            anomalies.append({
                "anomaly_id": f"ANOM-{anomaly_id:04d}",
                "product_id": product["id"],
                "product_name": product["name"],
                "category": product["category"],
                "anomaly_type": "spike" if is_spike else "drop",
                "severity": (
                    "critical" if abs(z_score) > 3.5
                    else "high" if abs(z_score) > 2.8
                    else "medium"
                ),
                "avg_daily_sales": avg_daily_sales,
                "actual_sales_today": actual_sales,
                "deviation_pct": deviation_pct,
                "z_score": round(z_score, 2),
                "std_dev": round(std_dev, 1),
                "likely_cause": rng.choice(causes),
                "affected_stores": [
                    {"store_id": sid, "city": STORE_CITIES.get(sid, "Unknown")}
                    for sid in affected_stores
                ],
                "revenue_impact_inr": revenue_impact,
                "recommendation": (
                    "Increase stock allocation to affected stores immediately"
                    if is_spike
                    else "Investigate root cause and consider temporary promotion"
                ),
                "detected_at": (
                    datetime(2026, 3, 3) - timedelta(hours=rng.randint(1, 24))
                ).isoformat() + "Z",
                "confidence": round(rng.uniform(0.72, 0.96), 2),
            })
            anomaly_id += 1

    # Sort by severity
    severity_order = {"critical": 0, "high": 1, "medium": 2}
    anomalies.sort(key=lambda a: severity_order.get(a["severity"], 99))
    return anomalies


# ── Dead Inventory Early Warning ──────────────────────────────

@lru_cache(maxsize=1)
def get_dead_inventory() -> list[dict]:
    """Identify products not sold in 30+ days (dead inventory).

    Returns inventory items at risk with aging analysis and
    recommended liquidation strategies.
    """
    rng = random.Random(2222)
    dead_items = []
    item_id = 1

    # Additional slow-moving products not in main catalog
    slow_movers = [
        {"name": "Bluetooth Speaker Retro",   "category": "Electronics", "base_price": 3499,  "cost": 2200},
        {"name": "Leather Belt Premium",       "category": "Clothing",    "base_price": 899,   "cost": 380},
        {"name": "Copper Water Bottle",        "category": "Home",        "base_price": 799,   "cost": 420},
        {"name": "Organic Honey 500g",         "category": "Groceries",   "base_price": 450,   "cost": 320},
        {"name": "Essential Oil Diffuser",     "category": "Home",        "base_price": 1299,  "cost": 680},
        {"name": "Woolen Shawl Kashmiri",      "category": "Clothing",    "base_price": 2499,  "cost": 1100},
        {"name": "Face Mask Pack (50)",        "category": "Beauty",      "base_price": 349,   "cost": 180},
        {"name": "Yoga Mat Premium",           "category": "Home",        "base_price": 999,   "cost": 450},
        {"name": "Rasgulla Tin 1kg",           "category": "Groceries",   "base_price": 250,   "cost": 170},
        {"name": "Hair Straightener Basic",    "category": "Beauty",      "base_price": 1499,  "cost": 750},
        {"name": "Table Fan Portable",         "category": "Home",        "base_price": 1899,  "cost": 1100},
        {"name": "Winter Jacket Heavy",        "category": "Clothing",    "base_price": 3499,  "cost": 1600},
    ]

    # Some main catalog products also dead in certain stores
    all_candidates = slow_movers + rng.sample(PRODUCT_CATALOG, 5)

    for product in all_candidates:
        days_since_last_sale = rng.randint(30, 120)
        quantity_on_hand = rng.randint(15, 300)
        base_price = product.get("base_price", 999)
        cost = product.get("cost", 500)

        inventory_value = quantity_on_hand * cost
        holding_cost_per_day = round(inventory_value * 0.0005, 0)  # ~18% annual holding cost
        total_holding_cost = round(holding_cost_per_day * days_since_last_sale, 0)

        # Aging category
        if days_since_last_sale >= 90:
            aging = "critical"
            recommended_discount = rng.randint(50, 70)
        elif days_since_last_sale >= 60:
            aging = "warning"
            recommended_discount = rng.randint(30, 50)
        else:
            aging = "watch"
            recommended_discount = rng.randint(15, 30)

        affected_stores = rng.sample(
            list(STORE_CITIES.keys()),
            rng.randint(3, min(15, len(STORE_CITIES))),
        )

        liquidation_value = round(quantity_on_hand * base_price * (1 - recommended_discount / 100), 0)

        dead_items.append({
            "item_id": f"DEAD-{item_id:04d}",
            "product_name": product["name"],
            "category": product.get("category", "Unknown"),
            "days_since_last_sale": days_since_last_sale,
            "aging_category": aging,
            "quantity_on_hand": quantity_on_hand,
            "inventory_value_inr": round(inventory_value, 0),
            "holding_cost_total_inr": total_holding_cost,
            "holding_cost_daily_inr": holding_cost_per_day,
            "base_price_inr": base_price,
            "cost_inr": cost,
            "recommended_discount_pct": recommended_discount,
            "estimated_liquidation_value_inr": liquidation_value,
            "write_off_risk_inr": round(inventory_value - liquidation_value, 0),
            "affected_stores": [
                {"store_id": sid, "city": STORE_CITIES.get(sid, "Unknown")}
                for sid in affected_stores
            ],
            "recommended_action": (
                "Immediate clearance sale — bundle with fast movers"
                if aging == "critical"
                else "Schedule markdown within 2 weeks"
                if aging == "warning"
                else "Monitor for 2 more weeks; prepare markdown plan"
            ),
            "potential_channels": rng.sample(
                ["in_store_clearance", "online_flash_sale", "employee_sale",
                 "bundle_deal", "donate_for_tax_benefit", "return_to_vendor"],
                rng.randint(2, 4),
            ),
            "detected_at": datetime(2026, 3, 3).isoformat() + "Z",
        })
        item_id += 1

    # Sort by aging severity then days
    aging_order = {"critical": 0, "warning": 1, "watch": 2}
    dead_items.sort(key=lambda d: (aging_order.get(d["aging_category"], 99), -d["days_since_last_sale"]))

    # Summary stats
    total_value_at_risk = sum(d["inventory_value_inr"] for d in dead_items)
    total_holding_cost = sum(d["holding_cost_total_inr"] for d in dead_items)

    return {
        "summary": {
            "total_dead_items": len(dead_items),
            "total_inventory_value_at_risk_inr": round(total_value_at_risk, 0),
            "total_accumulated_holding_cost_inr": round(total_holding_cost, 0),
            "critical_items": sum(1 for d in dead_items if d["aging_category"] == "critical"),
            "warning_items": sum(1 for d in dead_items if d["aging_category"] == "warning"),
            "watch_items": sum(1 for d in dead_items if d["aging_category"] == "watch"),
        },
        "items": dead_items,
        "recommendations": [
            "Run 'Clearance Carnival' this weekend for all critical items",
            "Bundle slow movers with top sellers at 15% combined discount",
            "Negotiate return-to-vendor for items with >90 day aging",
            "Set up automated alert when any SKU crosses 21-day zero-sale threshold",
            "Review procurement process — prevent over-ordering of seasonal items",
        ],
    }


# ── Promotion ROI Predictor ──────────────────────────────────

def predict_promotion_roi(params: dict = None) -> dict:
    """Predict ROI for a proposed promotion.

    Args:
        params: Promotion parameters with keys:
            - product_category (str): Target category
            - discount_pct (float): Proposed discount percentage
            - duration_days (int): Promotion duration
            - target_stores (list[int]): Store IDs (optional, defaults to all)
            - channel (str): "in_store", "online", "both"

    Returns:
        Predicted promotion performance including ROI, revenue lift, and risks.
    """
    if params is None:
        params = {
            "product_category": "Clothing",
            "discount_pct": 20,
            "duration_days": 7,
            "target_stores": list(range(1, 51)),
            "channel": "both",
        }

    rng = random.Random(hash(str(sorted(params.items()))) % 2**31)

    category = params.get("product_category", "Clothing")
    discount_pct = params.get("discount_pct", 20)
    duration_days = params.get("duration_days", 7)
    target_stores = params.get("target_stores", list(range(1, 51)))
    channel = params.get("channel", "both")

    num_stores = len(target_stores)

    # Category-specific elasticity
    elasticity = {
        "Electronics": 1.8,
        "Clothing": 2.2,
        "Beauty": 1.5,
        "Home": 1.6,
        "Groceries": 1.2,
    }.get(category, 1.5)

    # Base daily revenue per store for category
    base_daily_rev = {
        "Electronics": rng.uniform(18000, 35000),
        "Clothing": rng.uniform(12000, 25000),
        "Beauty": rng.uniform(8000, 15000),
        "Home": rng.uniform(6000, 12000),
        "Groceries": rng.uniform(20000, 45000),
    }.get(category, rng.uniform(10000, 20000))

    # Predicted lift
    volume_lift_pct = discount_pct * elasticity * rng.uniform(0.8, 1.2)
    revenue_lift_pct = volume_lift_pct - discount_pct  # Net after discount
    channel_multiplier = 1.0 if channel == "in_store" else 1.15 if channel == "online" else 1.3

    baseline_revenue = base_daily_rev * num_stores * duration_days
    incremental_revenue = baseline_revenue * (revenue_lift_pct / 100) * channel_multiplier
    discount_cost = baseline_revenue * (1 + volume_lift_pct / 100) * (discount_pct / 100)
    marketing_cost = rng.uniform(25000, 150000)
    total_cost = discount_cost + marketing_cost
    net_incremental = incremental_revenue - marketing_cost

    roi = round(net_incremental / total_cost, 2) if total_cost > 0 else 0

    # Cannibalization risk
    cannibal_risk = (
        "high" if discount_pct > 35
        else "medium" if discount_pct > 20
        else "low"
    )
    cannibal_pct = rng.uniform(5, 25) if cannibal_risk != "low" else rng.uniform(1, 8)

    # Margin impact
    avg_margin = {
        "Electronics": 0.22,
        "Clothing": 0.48,
        "Beauty": 0.42,
        "Home": 0.35,
        "Groceries": 0.18,
    }.get(category, 0.30)

    margin_after_promo = max(0, avg_margin - discount_pct / 100)
    margin_impact_pct = round((margin_after_promo - avg_margin) / avg_margin * 100, 1)

    return {
        "prediction_id": f"PROMO-PRED-{rng.randint(10000, 99999)}",
        "input_params": params,
        "predicted_performance": {
            "roi": roi,
            "roi_label": (
                "excellent" if roi > 2.5
                else "good" if roi > 1.5
                else "acceptable" if roi > 1.0
                else "poor" if roi > 0
                else "negative"
            ),
            "baseline_revenue_inr": round(baseline_revenue, 0),
            "incremental_revenue_inr": round(incremental_revenue, 0),
            "total_promotion_cost_inr": round(total_cost, 0),
            "discount_cost_inr": round(discount_cost, 0),
            "marketing_cost_inr": round(marketing_cost, 0),
            "net_incremental_revenue_inr": round(net_incremental, 0),
            "volume_lift_pct": round(volume_lift_pct, 1),
            "revenue_lift_pct": round(revenue_lift_pct, 1),
        },
        "risk_assessment": {
            "cannibalization_risk": cannibal_risk,
            "cannibalization_pct": round(cannibal_pct, 1),
            "margin_impact_pct": margin_impact_pct,
            "current_margin_pct": round(avg_margin * 100, 1),
            "margin_during_promo_pct": round(margin_after_promo * 100, 1),
            "stockout_risk": (
                "high" if volume_lift_pct > 40
                else "medium" if volume_lift_pct > 25
                else "low"
            ),
            "brand_dilution_risk": "high" if discount_pct > 40 else "low",
        },
        "recommendations": [
            rec for rec in [
                f"Proceed with promotion — predicted ROI of {roi:.1f}x is {'above' if roi > 1.5 else 'near'} target"
                if roi > 1.0 else f"Reconsider — predicted ROI of {roi:.1f}x is below breakeven",
                f"Consider reducing discount to {max(5, discount_pct - 5)}% — similar lift at better margin"
                if discount_pct > 25 else None,
                "Pre-stock affected stores to prevent stockout during promotion"
                if volume_lift_pct > 30 else None,
                f"Monitor {category} category for post-promotion demand dip"
                if duration_days > 5 else None,
                "Use targeted digital channels to reduce cannibalization"
                if cannibal_risk != "low" else None,
                "Run A/B test on 5 stores before full rollout"
                if num_stores > 20 else None,
            ]
            if rec is not None
        ],
        "comparable_past_promotions": [
            {
                "promo_name": f"{category} {rng.choice(['Mega', 'Super', 'Flash', 'Weekend'])} Sale — {rng.choice(['Jan', 'Feb', 'Nov', 'Dec'])} 2025",
                "discount_pct": rng.randint(10, 35),
                "actual_roi": round(rng.uniform(0.5, 3.5), 2),
                "stores": rng.randint(10, 50),
                "duration_days": rng.randint(3, 14),
            }
            for _ in range(3)
        ],
        "predicted_at": datetime(2026, 3, 3).isoformat() + "Z",
        "model_version": "promo-roi-v1.3-mock",
        "confidence_interval": {
            "roi_low": round(roi * rng.uniform(0.6, 0.8), 2),
            "roi_high": round(roi * rng.uniform(1.2, 1.5), 2),
        },
    }


# ── Store Fatigue Index ───────────────────────────────────────

@lru_cache(maxsize=1)
def get_store_fatigue() -> list[dict]:
    """Calculate store fatigue index — performance degradation over time.

    Tracks metrics like declining conversion rate, increasing complaint
    frequency, and staff turnover indicators that suggest a store needs
    operational attention or staff rotation.
    """
    rng = random.Random(3333)
    fatigue_data = []

    for store_id, city in STORE_CITIES.items():
        # Base performance
        base_conversion = rng.uniform(15, 35)  # % of visitors who buy
        base_aov = rng.uniform(800, 2200)       # Average order value INR
        months_since_refresh = rng.randint(1, 24)

        # Fatigue increases with time since last refresh/rotation
        fatigue_factor = min(1.0, months_since_refresh / 18)  # Max fatigue at 18 months
        noise = rng.uniform(-0.1, 0.1)
        fatigue_score = round((fatigue_factor + noise) * 100, 1)
        fatigue_score = max(0, min(100, fatigue_score))

        # Current metrics (degraded by fatigue)
        current_conversion = round(base_conversion * (1 - fatigue_factor * 0.3), 1)
        current_aov = round(base_aov * (1 - fatigue_factor * 0.15), 0)
        complaint_rate = round(rng.uniform(2, 8) * (1 + fatigue_factor * 1.5), 1)
        staff_turnover_pct = round(rng.uniform(5, 15) * (1 + fatigue_factor * 0.8), 1)

        # Performance trend (last 4 weeks)
        weekly_trend = []
        for week in range(4):
            weekly_fatigue = fatigue_factor * (0.85 + week * 0.05)
            weekly_trend.append({
                "week": f"W{4 - week}",
                "conversion_rate": round(base_conversion * (1 - weekly_fatigue * 0.3), 1),
                "avg_order_value_inr": round(base_aov * (1 - weekly_fatigue * 0.15), 0),
                "complaint_count": rng.randint(2, 15),
                "footfall": rng.randint(400, 2500),
            })

        fatigue_label = (
            "critical" if fatigue_score >= 75
            else "high" if fatigue_score >= 50
            else "moderate" if fatigue_score >= 30
            else "healthy"
        )

        fatigue_data.append({
            "store_id": store_id,
            "store_name": f"FreshMart #{store_id:03d}",
            "city": city,
            "fatigue_score": fatigue_score,
            "fatigue_label": fatigue_label,
            "months_since_last_refresh": months_since_refresh,
            "current_metrics": {
                "conversion_rate_pct": current_conversion,
                "avg_order_value_inr": current_aov,
                "complaint_rate_per_1000_visitors": complaint_rate,
                "staff_turnover_pct": staff_turnover_pct,
                "customer_satisfaction_score": round(max(1, 5 - fatigue_factor * 2.5 + rng.uniform(-0.3, 0.3)), 1),
            },
            "baseline_metrics": {
                "conversion_rate_pct": round(base_conversion, 1),
                "avg_order_value_inr": round(base_aov, 0),
            },
            "performance_degradation": {
                "conversion_drop_pct": round((base_conversion - current_conversion) / base_conversion * 100, 1),
                "aov_drop_pct": round((base_aov - current_aov) / base_aov * 100, 1),
            },
            "weekly_trend": weekly_trend,
            "needs_staff_rotation": fatigue_score >= 50,
            "needs_store_refresh": months_since_refresh >= 12,
            "recommended_actions": [
                action for action in [
                    "Rotate store manager and key staff immediately"
                    if fatigue_score >= 75 else None,
                    "Schedule store refresh (lighting, layout, signage)"
                    if months_since_refresh >= 12 else None,
                    "Conduct staff engagement survey"
                    if staff_turnover_pct > 15 else None,
                    "Run mystery shopper audit"
                    if complaint_rate > 8 else None,
                    "Implement weekly team huddle for motivation"
                    if fatigue_score >= 30 else None,
                    "Store performing well — maintain current operations"
                    if fatigue_score < 20 else None,
                ]
                if action is not None
            ],
            "estimated_revenue_recovery_inr": round(
                (fatigue_factor * base_aov * rng.uniform(50, 200)),
                0,
            ) if fatigue_score >= 30 else 0,
        })

    # Sort by fatigue score descending
    fatigue_data.sort(key=lambda f: -f["fatigue_score"])

    return fatigue_data


# ── Weather-Aware Demand Forecast ─────────────────────────────

@lru_cache(maxsize=1)
def get_weather_demand_forecast() -> dict:
    """Generate weather-aware demand forecasts for the next 7 days.

    Models how temperature, rainfall, and weather conditions impact
    category-level demand across different cities.
    """
    rng = random.Random(4444)
    base_date = datetime(2026, 3, 3)

    # City-level weather patterns (March in India)
    city_weather_profiles = {
        "Mumbai":     {"temp_range": (28, 34), "rain_prob": 0.05, "humidity": (60, 80)},
        "Delhi":      {"temp_range": (22, 32), "rain_prob": 0.10, "humidity": (40, 60)},
        "Pune":       {"temp_range": (24, 33), "rain_prob": 0.08, "humidity": (35, 55)},
        "Bangalore":  {"temp_range": (22, 30), "rain_prob": 0.15, "humidity": (45, 65)},
        "Hyderabad":  {"temp_range": (26, 36), "rain_prob": 0.05, "humidity": (30, 50)},
        "Chennai":    {"temp_range": (28, 35), "rain_prob": 0.08, "humidity": (65, 85)},
        "Kolkata":    {"temp_range": (25, 33), "rain_prob": 0.10, "humidity": (55, 75)},
        "Ahmedabad":  {"temp_range": (25, 36), "rain_prob": 0.03, "humidity": (25, 45)},
        "Jaipur":     {"temp_range": (22, 34), "rain_prob": 0.05, "humidity": (25, 45)},
        "Kochi":      {"temp_range": (26, 32), "rain_prob": 0.20, "humidity": (70, 85)},
    }

    # Weather impact multipliers by category
    # Format: {condition: {category: multiplier}}
    weather_impact = {
        "hot": {
            "Electronics": 0.90, "Clothing": 0.85, "Beauty": 1.15,
            "Home": 1.10, "Groceries": 1.05,
        },
        "heavy_rain": {
            "Electronics": 0.70, "Clothing": 0.60, "Beauty": 0.75,
            "Home": 0.80, "Groceries": 0.85,
        },
        "light_rain": {
            "Electronics": 0.85, "Clothing": 0.80, "Beauty": 0.90,
            "Home": 0.90, "Groceries": 0.95,
        },
        "sunny": {
            "Electronics": 1.05, "Clothing": 1.10, "Beauty": 1.05,
            "Home": 1.00, "Groceries": 1.00,
        },
        "partly_cloudy": {
            "Electronics": 1.00, "Clothing": 1.05, "Beauty": 1.00,
            "Home": 1.00, "Groceries": 1.00,
        },
    }

    # Base daily demand per category (INR, all stores in a city)
    base_demand = {
        "Electronics": 180000,
        "Clothing": 120000,
        "Beauty": 65000,
        "Home": 55000,
        "Groceries": 250000,
    }

    city_forecasts = []
    for city, profile in city_weather_profiles.items():
        daily_forecasts = []

        for day_offset in range(7):
            date = base_date + timedelta(days=day_offset)
            temp_min, temp_max = profile["temp_range"]
            temp = round(rng.uniform(temp_min, temp_max), 1)

            # Determine weather condition
            if rng.random() < profile["rain_prob"]:
                condition = rng.choice(["light_rain", "heavy_rain", "thunderstorm"])
            elif temp > 35:
                condition = "hot"
            elif temp > 30:
                condition = rng.choice(["sunny", "hot", "partly_cloudy"])
            else:
                condition = rng.choice(["sunny", "partly_cloudy", "cloudy"])

            humidity = rng.randint(*profile["humidity"])

            # Calculate demand per category with weather impact
            category_demands = {}
            for category in CATEGORIES:
                base = base_demand[category]
                # City size factor
                city_factor = rng.uniform(0.6, 1.4)
                # Weather impact
                w_impact = weather_impact.get(
                    condition, weather_impact["sunny"]
                ).get(category, 1.0)
                # Weekend boost
                is_weekend = date.weekday() >= 5
                weekend_factor = 1.20 if is_weekend else 1.0
                # Daily noise
                noise = rng.uniform(0.90, 1.10)

                predicted = round(
                    base * city_factor * w_impact * weekend_factor * noise, 0
                )
                weather_adjustment_pct = round((w_impact - 1.0) * 100, 1)

                category_demands[category] = {
                    "predicted_demand_inr": predicted,
                    "weather_adjustment_pct": weather_adjustment_pct,
                    "is_weather_sensitive": abs(weather_adjustment_pct) > 5,
                }

            total_demand = sum(
                cd["predicted_demand_inr"] for cd in category_demands.values()
            )

            daily_forecasts.append({
                "date": date.strftime("%Y-%m-%d"),
                "day_of_week": date.strftime("%A"),
                "is_weekend": date.weekday() >= 5,
                "weather": {
                    "condition": condition,
                    "temperature_c": temp,
                    "humidity_pct": humidity,
                    "rain_probability_pct": round(
                        (0.8 if condition in ("heavy_rain", "thunderstorm")
                         else 0.5 if condition == "light_rain"
                         else profile["rain_prob"]) * 100, 0
                    ),
                },
                "category_forecasts": category_demands,
                "total_predicted_demand_inr": total_demand,
            })

        # City-level summary
        total_7d = sum(d["total_predicted_demand_inr"] for d in daily_forecasts)
        weather_sensitive_days = sum(
            1 for d in daily_forecasts
            if d["weather"]["condition"] in ("heavy_rain", "thunderstorm", "hot")
        )

        city_forecasts.append({
            "city": city,
            "forecast_period": {
                "start": base_date.strftime("%Y-%m-%d"),
                "end": (base_date + timedelta(days=6)).strftime("%Y-%m-%d"),
            },
            "total_predicted_demand_7d_inr": round(total_7d, 0),
            "weather_sensitive_days": weather_sensitive_days,
            "daily_forecasts": daily_forecasts,
            "weather_advisory": (
                f"Expect {weather_sensitive_days} weather-impacted days this week. "
                f"Adjust staffing and inventory for {'rain' if profile['rain_prob'] > 0.10 else 'heat'} impact."
                if weather_sensitive_days > 2
                else "Normal weather expected. No special adjustments needed."
            ),
        })

    # Global summary
    total_all_cities = sum(cf["total_predicted_demand_7d_inr"] for cf in city_forecasts)
    most_impacted_city = max(city_forecasts, key=lambda cf: cf["weather_sensitive_days"])

    return {
        "summary": {
            "forecast_period": {
                "start": base_date.strftime("%Y-%m-%d"),
                "end": (base_date + timedelta(days=6)).strftime("%Y-%m-%d"),
            },
            "total_predicted_demand_7d_inr": round(total_all_cities, 0),
            "cities_covered": len(city_forecasts),
            "most_weather_impacted_city": most_impacted_city["city"],
            "model_version": "weather-demand-v1.2-mock",
        },
        "city_forecasts": city_forecasts,
        "category_weather_sensitivity": {
            "most_sensitive": "Clothing",
            "least_sensitive": "Groceries",
            "sensitivity_ranking": [
                {"category": "Clothing",    "sensitivity_score": 8.5, "note": "Heavy rain reduces footfall; summer heat shifts fabric preferences"},
                {"category": "Electronics", "sensitivity_score": 6.2, "note": "Rain reduces walk-in traffic; online compensates partially"},
                {"category": "Beauty",      "sensitivity_score": 5.8, "note": "Summer heat drives sunscreen/skincare; rain reduces salon visits"},
                {"category": "Home",        "sensitivity_score": 4.5, "note": "Moderate impact; fans/coolers spike in heat"},
                {"category": "Groceries",   "sensitivity_score": 2.1, "note": "Essential demand is weather-resilient; delivery offsets rain impact"},
            ],
        },
        "actionable_insights": [
            "Stock up on umbrellas and rain gear in Kochi and Bangalore — higher rain probability this week",
            "Extend store hours on sunny weekend days to capture peak footfall",
            "Shift Electronics promotions to online channels on rainy forecast days",
            "Pre-position summer Clothing inventory as temperatures cross 30C in Delhi and Hyderabad",
            "Increase Groceries home-delivery capacity on forecasted rain days",
        ],
        "generated_at": datetime(2026, 3, 3).isoformat() + "Z",
    }

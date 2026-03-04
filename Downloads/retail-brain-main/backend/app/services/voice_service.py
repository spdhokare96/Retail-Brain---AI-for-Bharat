"""Voice Assistant Service.

Processes natural language queries about retail data using keyword-based
matching. Returns structured responses with data points and suggested
follow-up questions. No external NLP required.
"""

import random
import re
import time
from datetime import datetime, timedelta
from functools import lru_cache

# ── Time-based seed — data varies each minute ────────────────
# Use minute-resolution so the same question asked within a minute
# gives a consistent answer, but feels fresh across calls.
def _voice_rng(base: int = 0) -> random.Random:
    return random.Random(int(time.time() // 60) + base)

# ── Response data generators ─────────────────────────────────

def _revenue_data() -> dict:
    rng = _voice_rng(101)
    today_revenue = round(rng.uniform(1850000, 2650000), 0)
    yesterday_revenue = round(rng.uniform(1750000, 2500000), 0)
    change_pct = round((today_revenue - yesterday_revenue) / yesterday_revenue * 100, 1)
    return {
        "text_response": (
            f"Today's total revenue across all stores is INR {today_revenue:,.0f}. "
            f"That's {'up' if change_pct > 0 else 'down'} {abs(change_pct)}% compared to yesterday. "
            f"Top performing city is Pune with INR {round(rng.uniform(380000, 520000), 0):,.0f}."
        ),
        "data_points": [
            {"label": "Today's Revenue", "value": f"INR {today_revenue:,.0f}"},
            {"label": "Yesterday's Revenue", "value": f"INR {yesterday_revenue:,.0f}"},
            {"label": "Change", "value": f"{'+' if change_pct > 0 else ''}{change_pct}%"},
            {"label": "Top City", "value": "Pune"},
            {"label": "Stores Reporting", "value": "48 / 50"},
        ],
        "suggested_followups": [
            "Which store had the highest revenue today?",
            "Show me revenue breakdown by category",
            "How does this compare to last week?",
        ],
    }


def _top_selling_data() -> dict:
    rng = _voice_rng(102)
    products = [
        ("Aashirvaad Atta 10kg", "Groceries", rng.randint(1200, 2400)),
        ("Tata Gold Tea 500g", "Groceries", rng.randint(900, 1800)),
        ("Cotton Kurta Set", "Clothing", rng.randint(600, 1100)),
        ("Maggi Noodles Family Pack", "Groceries", rng.randint(800, 1500)),
        ("Himalaya Face Wash", "Beauty", rng.randint(500, 900)),
        ("Amul Butter 500g", "Groceries", rng.randint(700, 1300)),
        ("SoundMax Earbuds Pro", "Electronics", rng.randint(200, 450)),
    ]
    products.sort(key=lambda p: -p[2])
    top5 = products[:5]

    return {
        "text_response": (
            f"The fastest selling product right now is {top5[0][0]} with "
            f"{top5[0][2]} units sold today. Groceries dominate the top sellers, "
            f"but {top5[2][0]} from {top5[2][1]} is also trending well."
        ),
        "data_points": [
            {"label": f"#{i+1} {p[0]}", "value": f"{p[2]} units ({p[1]})"}
            for i, p in enumerate(top5)
        ],
        "suggested_followups": [
            "Which products are trending up this week?",
            "Show me top sellers by category",
            "Any products selling unusually fast?",
        ],
    }


def _low_stock_data() -> dict:
    rng = _voice_rng(103)
    low_stock_items = [
        {"product": "ByteWave Tablet 10\"",   "category": "Electronics", "stock": rng.randint(3, 12),  "stores_affected": rng.randint(3, 8)},
        {"product": "Silk Saree Collection",   "category": "Clothing",    "stock": rng.randint(5, 15),  "stores_affected": rng.randint(2, 6)},
        {"product": "Prestige Mixer Grinder",  "category": "Home",        "stock": rng.randint(4, 10),  "stores_affected": rng.randint(4, 9)},
        {"product": "Lakme Foundation SPF30",  "category": "Beauty",      "stock": rng.randint(8, 20),  "stores_affected": rng.randint(2, 5)},
        {"product": "Fortune Sunflower Oil 5L","category": "Groceries",   "stock": rng.randint(10, 25), "stores_affected": rng.randint(5, 12)},
        {"product": "SmartView LED 43\"",      "category": "Electronics", "stock": rng.randint(2, 8),   "stores_affected": rng.randint(3, 7)},
    ]
    low_stock_items.sort(key=lambda x: x["stock"])

    total_affected = sum(item["stores_affected"] for item in low_stock_items)
    return {
        "text_response": (
            f"There are {len(low_stock_items)} products below safety stock levels. "
            f"Most critical is {low_stock_items[0]['product']} with only {low_stock_items[0]['stock']} "
            f"units left across {low_stock_items[0]['stores_affected']} stores. "
            f"Total of {total_affected} store-level stockouts need attention."
        ),
        "data_points": [
            {"label": item["product"], "value": f"{item['stock']} units — {item['stores_affected']} stores"}
            for item in low_stock_items
        ],
        "suggested_followups": [
            "When will the next shipment arrive?",
            "Which stores are most affected?",
            "Can we transfer stock from nearby stores?",
        ],
    }


def _staff_data() -> dict:
    rng = _voice_rng(104)
    day_of_week = datetime(2026, 3, 3).strftime("%A")
    total_staff = rng.randint(380, 450)
    present_today = total_staff - rng.randint(15, 45)
    extra_needed = rng.randint(8, 25)

    return {
        "text_response": (
            f"Today is {day_of_week}. We have {present_today} staff present "
            f"out of {total_staff} total across all stores. Based on expected footfall, "
            f"we need {extra_needed} additional staff — mainly in Mumbai and Pune evening shifts. "
            f"3 stores are currently understaffed."
        ),
        "data_points": [
            {"label": "Total Staff Scheduled", "value": str(total_staff)},
            {"label": "Present Today", "value": str(present_today)},
            {"label": "Absent", "value": str(total_staff - present_today)},
            {"label": "Additional Staff Needed", "value": str(extra_needed)},
            {"label": "Understaffed Stores", "value": "3 (Mumbai #003, Pune #010, Pune #014)"},
            {"label": "Peak Hours Today", "value": "5:00 PM - 9:00 PM"},
        ],
        "suggested_followups": [
            "Which stores need more staff right now?",
            "Show me attendance trends for this week",
            "Can we redistribute staff from overstaffed stores?",
        ],
    }


def _forecast_data() -> dict:
    rng = _voice_rng(105)
    categories = {
        "Groceries":   round(rng.uniform(800000, 1200000), 0),
        "Clothing":    round(rng.uniform(350000, 600000), 0),
        "Electronics": round(rng.uniform(250000, 500000), 0),
        "Beauty":      round(rng.uniform(180000, 350000), 0),
        "Home":        round(rng.uniform(120000, 280000), 0),
    }
    total = sum(categories.values())

    return {
        "text_response": (
            f"Tomorrow's forecasted revenue is INR {total:,.0f}. "
            f"Groceries leads with INR {categories['Groceries']:,.0f}, followed by "
            f"Clothing at INR {categories['Clothing']:,.0f}. "
            f"Our forecast model accuracy is 85.3% (MAPE 14.7%)."
        ),
        "data_points": [
            {"label": f"{cat} Forecast", "value": f"INR {val:,.0f}"}
            for cat, val in sorted(categories.items(), key=lambda x: -x[1])
        ] + [
            {"label": "Total Forecast", "value": f"INR {total:,.0f}"},
            {"label": "Model Accuracy", "value": "85.3%"},
        ],
        "suggested_followups": [
            "What about next week's forecast?",
            "Which category is growing fastest?",
            "Any unusual demand patterns?",
        ],
    }


def _churn_data() -> dict:
    rng = _voice_rng(106)
    high_risk = rng.randint(120, 180)
    medium_risk = rng.randint(250, 400)
    value_at_risk = round(rng.uniform(1500000, 3500000), 0)

    return {
        "text_response": (
            f"We have {high_risk} customers at high churn risk and {medium_risk} at medium risk. "
            f"Total customer lifetime value at risk is INR {value_at_risk:,.0f}. "
            f"Most churn-prone segment is young professionals in Mumbai who haven't purchased in 45+ days."
        ),
        "data_points": [
            {"label": "High Risk Customers", "value": str(high_risk)},
            {"label": "Medium Risk Customers", "value": str(medium_risk)},
            {"label": "Revenue at Risk", "value": f"INR {value_at_risk:,.0f}"},
            {"label": "Top Churn Segment", "value": "Young Professionals (Mumbai)"},
            {"label": "Avg Days Since Purchase", "value": "52 days"},
            {"label": "Recommended Action", "value": "Personalized win-back campaign"},
        ],
        "suggested_followups": [
            "What win-back offers should we send?",
            "Which stores have the most churn?",
            "What's our retention rate this month?",
        ],
    }


def _promotion_data() -> dict:
    rng = _voice_rng(107)
    active_promos = rng.randint(6, 14)
    total_discount_given = round(rng.uniform(250000, 600000), 0)
    incremental_revenue = round(total_discount_given * rng.uniform(1.8, 3.5), 0)

    return {
        "text_response": (
            f"Currently {active_promos} promotions are active. "
            f"Total discount given: INR {total_discount_given:,.0f}. "
            f"Incremental revenue generated: INR {incremental_revenue:,.0f} — "
            f"that's a {round(incremental_revenue / total_discount_given, 1)}x return. "
            f"Best performing: 'Weekend Grocery Bonanza' at 4.2x ROI."
        ),
        "data_points": [
            {"label": "Active Promotions", "value": str(active_promos)},
            {"label": "Total Discount Value", "value": f"INR {total_discount_given:,.0f}"},
            {"label": "Incremental Revenue", "value": f"INR {incremental_revenue:,.0f}"},
            {"label": "Overall ROI", "value": f"{round(incremental_revenue / total_discount_given, 1)}x"},
            {"label": "Best Promotion", "value": "Weekend Grocery Bonanza (4.2x)"},
            {"label": "Worst Promotion", "value": "Electronics Clearance (0.8x)"},
        ],
        "suggested_followups": [
            "Should we extend any current promotions?",
            "What promotion should I run next?",
            "Show me promotion history for this month",
        ],
    }


def _store_performance_data() -> dict:
    rng = _voice_rng(108)
    top_stores = [
        ("FreshMart #007 (Delhi)", round(rng.uniform(280000, 380000), 0)),
        ("FreshMart #016 (Bangalore)", round(rng.uniform(260000, 350000), 0)),
        ("FreshMart #001 (Mumbai)", round(rng.uniform(240000, 320000), 0)),
    ]
    bottom_stores = [
        ("FreshMart #038 (Vizag)", round(rng.uniform(45000, 85000), 0)),
        ("FreshMart #014 (Pune)", round(rng.uniform(50000, 90000), 0)),
    ]

    return {
        "text_response": (
            f"Top performing store today is {top_stores[0][0]} with "
            f"INR {top_stores[0][1]:,.0f} revenue. "
            f"Bottom performer is {bottom_stores[0][0]} at INR {bottom_stores[0][1]:,.0f}. "
            f"Pune store #014 has been underperforming for 2 weeks — possible staff or sentiment issue."
        ),
        "data_points": [
            {"label": f"Top #{i+1}: {s[0]}", "value": f"INR {s[1]:,.0f}"}
            for i, s in enumerate(top_stores)
        ] + [
            {"label": f"Bottom: {s[0]}", "value": f"INR {s[1]:,.0f}"}
            for s in bottom_stores
        ],
        "suggested_followups": [
            "Why is Pune #014 underperforming?",
            "Compare Delhi vs Mumbai store performance",
            "Show me store rankings by city",
        ],
    }


def _default_response(query: str) -> dict:
    return {
        "text_response": (
            f"I understood your query: \"{query}\". "
            f"I can help you with revenue, sales, inventory, staffing, forecasts, "
            f"customer churn, promotions, and store performance. "
            f"Try asking something like 'What's today's revenue?' or 'Low stock items?'."
        ),
        "data_points": [
            {"label": "Query Received", "value": query},
            {"label": "Status", "value": "Could not match to a specific data domain"},
        ],
        "suggested_followups": [
            "What's today's revenue?",
            "What's selling fastest?",
            "Low stock items?",
            "Staff needed today?",
            "Show me tomorrow's forecast",
            "Any customers at churn risk?",
        ],
    }


# ── Keyword-to-handler mapping ───────────────────────────────

_QUERY_HANDLERS = [
    {
        "keywords": ["revenue", "sales today", "today's revenue", "today revenue", "earning", "turnover", "how much sold"],
        "handler": _revenue_data,
    },
    {
        "keywords": ["selling fastest", "top selling", "best seller", "hot product", "trending product", "what's selling", "popular"],
        "handler": _top_selling_data,
    },
    {
        "keywords": ["low stock", "out of stock", "stockout", "inventory low", "running out", "shortage", "stock alert"],
        "handler": _low_stock_data,
    },
    {
        "keywords": ["staff", "employee", "manpower", "workforce", "attendance", "people needed", "hiring"],
        "handler": _staff_data,
    },
    {
        "keywords": ["forecast", "prediction", "tomorrow", "next week", "demand forecast", "expected sales", "projected"],
        "handler": _forecast_data,
    },
    {
        "keywords": ["churn", "losing customer", "customer risk", "retention", "lapsed", "inactive customer", "win back"],
        "handler": _churn_data,
    },
    {
        "keywords": ["promotion", "discount", "offer", "deal", "campaign", "promo", "sale event", "coupon"],
        "handler": _promotion_data,
    },
    {
        "keywords": ["store performance", "best store", "worst store", "top store", "bottom store", "store ranking", "compare stores"],
        "handler": _store_performance_data,
    },
]


# ── Public API ────────────────────────────────────────────────

def process_voice_query(query: str) -> dict:
    """Process a natural language query about retail data.

    Uses keyword-based matching to route to the appropriate data handler.
    Returns structured response with text, data points, and follow-ups.

    Args:
        query: Natural language question string.

    Returns:
        dict with keys: text_response, data_points, suggested_followups,
        plus metadata about the query processing.
    """
    query_lower = query.lower().strip()

    # Try each handler's keywords
    matched_handler = None
    matched_domain = None
    confidence = 0.0

    for handler_config in _QUERY_HANDLERS:
        for keyword in handler_config["keywords"]:
            if keyword in query_lower:
                matched_handler = handler_config["handler"]
                matched_domain = keyword
                # Longer keyword matches get higher confidence
                confidence = min(0.95, 0.60 + len(keyword) * 0.02)
                break
        if matched_handler:
            break

    if matched_handler:
        response = matched_handler()
    else:
        response = _default_response(query)
        matched_domain = "unknown"
        confidence = 0.0

    # Add metadata
    response["metadata"] = {
        "original_query": query,
        "matched_domain": matched_domain,
        "confidence": round(confidence, 2),
        "processed_at": datetime(2026, 3, 3).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "engine": "keyword_match_v1",
    }

    return response

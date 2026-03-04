"""Demo Story Mode — Narrative scenario engine for Retail Brain OS.

Tells the story of Ravi, who runs FreshMart Fashion, an 8-store fashion
retail chain in Pune. The AI detects three simultaneous threats and
orchestrates a coordinated response, demonstrating the full power of
Retail Brain OS in a single compelling walkthrough.

This is the "wow factor" demo for hackathon presentations.
"""

from datetime import datetime, timedelta

# ── Timestamps ────────────────────────────────────────────────────────────
# Anchored to a realistic Monday morning so the story flows naturally.
_BASE_TIME = datetime(2026, 3, 2, 9, 0, 0)  # Monday 9:00 AM IST


def _ts(minutes_offset: int) -> str:
    """Return ISO timestamp offset from base time."""
    return (_BASE_TIME + timedelta(minutes=minutes_offset)).isoformat() + "+05:30"


# ── Retailer Profile ─────────────────────────────────────────────────────

_RETAILER_PROFILE = {
    "name": "Ravi Kulkarni",
    "role": "Founder & CEO",
    "company": "FreshMart Fashion",
    "tagline": "Pune's fastest-growing fashion retail chain",
    "city": "Pune",
    "state": "Maharashtra",
    "store_count": 8,
    "employee_count": 124,
    "annual_revenue_inr": 18_50_00_000,  # 18.5 Cr
    "annual_revenue_display": "18.5 Cr",
    "avg_monthly_revenue_inr": 1_54_00_000,
    "customer_base": 42_000,
    "loyalty_members": 18_600,
    "categories": [
        "Men's Ethnic Wear",
        "Women's Western Wear",
        "Kids' Fashion",
        "Winter Jackets & Outerwear",
        "Rainwear & Accessories",
        "Footwear",
        "Fashion Accessories",
    ],
    "stores": [
        {
            "id": "FM-01",
            "name": "FreshMart Koregaon Park",
            "area": "Koregaon Park",
            "type": "flagship",
            "sqft": 4200,
            "monthly_revenue_inr": 28_50_000,
            "staff_count": 22,
        },
        {
            "id": "FM-02",
            "name": "FreshMart Viman Nagar",
            "area": "Viman Nagar",
            "type": "standard",
            "sqft": 2800,
            "monthly_revenue_inr": 22_00_000,
            "staff_count": 16,
        },
        {
            "id": "FM-03",
            "name": "FreshMart Hinjewadi",
            "area": "Hinjewadi",
            "type": "standard",
            "sqft": 2600,
            "monthly_revenue_inr": 19_50_000,
            "staff_count": 15,
        },
        {
            "id": "FM-04",
            "name": "FreshMart Kothrud",
            "area": "Kothrud",
            "type": "standard",
            "sqft": 2400,
            "monthly_revenue_inr": 17_80_000,
            "staff_count": 14,
        },
        {
            "id": "FM-05",
            "name": "FreshMart Baner",
            "area": "Baner",
            "type": "premium",
            "sqft": 3100,
            "monthly_revenue_inr": 21_00_000,
            "staff_count": 18,
        },
        {
            "id": "FM-06",
            "name": "FreshMart Wakad",
            "area": "Wakad",
            "type": "standard",
            "sqft": 2200,
            "monthly_revenue_inr": 15_20_000,
            "staff_count": 13,
        },
        {
            "id": "FM-07",
            "name": "FreshMart Hadapsar",
            "area": "Hadapsar",
            "type": "value",
            "sqft": 2000,
            "monthly_revenue_inr": 14_00_000,
            "staff_count": 13,
        },
        {
            "id": "FM-08",
            "name": "FreshMart Aundh",
            "area": "Aundh",
            "type": "standard",
            "sqft": 2500,
            "monthly_revenue_inr": 16_00_000,
            "staff_count": 13,
        },
    ],
    "tech_stack": [
        "POS: Unicommerce",
        "ERP: Tally Prime + custom modules",
        "CRM: In-house loyalty app (18,600 users)",
        "Analytics: Retail Brain OS (just deployed)",
    ],
    "avatar_url": "/assets/avatars/ravi.png",
    "quote": "I built this chain with gut instinct for 12 years. Now the AI sees "
             "things I couldn't. It's like having a co-pilot who never sleeps.",
}


# ── KPI Snapshots ────────────────────────────────────────────────────────

_KPI_BEFORE = {
    "daily_revenue_inr": 5_14_000,
    "daily_revenue_display": "5.14L",
    "weekly_revenue_inr": 35_98_000,
    "weekly_revenue_display": "35.98L",
    "footfall_daily": 2_840,
    "inventory_health_pct": 71.2,
    "gross_margin_pct": 38.4,
    "customer_satisfaction": 4.1,
    "online_order_share_pct": 12.5,
    "slow_moving_units": 340,
    "slow_moving_value_inr": 5_78_000,
    "sell_through_rate_pct": 62.8,
    "staff_utilization_pct": 74.0,
}

_KPI_AFTER = {
    "daily_revenue_inr": 6_38_000,
    "daily_revenue_display": "6.38L",
    "weekly_revenue_inr": 44_66_000,
    "weekly_revenue_display": "44.66L",
    "footfall_daily": 2_520,
    "inventory_health_pct": 86.7,
    "gross_margin_pct": 36.1,
    "customer_satisfaction": 4.4,
    "online_order_share_pct": 21.3,
    "slow_moving_units": 85,
    "slow_moving_value_inr": 1_44_500,
    "sell_through_rate_pct": 78.4,
    "staff_utilization_pct": 89.2,
}

_KPI_DELTA = {
    "daily_revenue_change_pct": +24.1,
    "footfall_change_pct": -11.3,
    "inventory_health_change_pts": +15.5,
    "gross_margin_change_pts": -2.3,
    "customer_satisfaction_change_pts": +0.3,
    "online_order_share_change_pts": +8.8,
    "slow_moving_units_cleared": 255,
    "slow_moving_recovery_inr": 4_33_500,
    "slow_moving_recovery_display": "4.33L",
    "sell_through_improvement_pts": +15.6,
    "staff_utilization_improvement_pts": +15.2,
    "net_profit_impact_inr": 1_87_000,
    "net_profit_impact_display": "+1.87L/week",
}


# ── Threats ───────────────────────────────────────────────────────────────

_THREATS = [
    {
        "id": "T1",
        "type": "competitor",
        "severity": "high",
        "confidence": 0.94,
        "title": "Reliance Trends launches 40% Off sale within 3 km",
        "summary": (
            "Reliance Trends Koregaon Park and Reliance Trends Baner have launched "
            "a 'Mega Monsoon Sale' with flat 40% off across all categories. Both "
            "locations are within 3 km of FreshMart FM-01 and FM-05."
        ),
        "detected_at": _ts(0),
        "source": "Competitor price monitoring + Google Maps foot-traffic API",
        "affected_stores": ["FM-01", "FM-05"],
        "affected_store_names": ["FreshMart Koregaon Park", "FreshMart Baner"],
        "estimated_revenue_impact_inr": -1_42_000,
        "estimated_revenue_impact_display": "-1.42L/week",
        "overlap_products": [
            {"name": "Men's Cotton Kurta Set", "our_price": 1899, "competitor_price": 1139},
            {"name": "Women's Printed Palazzo Pants", "our_price": 1299, "competitor_price": 779},
            {"name": "Unisex Denim Jacket", "our_price": 2499, "competitor_price": 1499},
            {"name": "Men's Formal Shirt (Cotton Blend)", "our_price": 1599, "competitor_price": 959},
            {"name": "Women's Embroidered Kurti", "our_price": 1199, "competitor_price": 719},
        ],
        "data_signals": [
            "Google Maps shows 35% foot-traffic increase at Reliance Trends Koregaon Park vs last week",
            "Social media sentiment: 1,200+ mentions of #RelianceTrendsSale in Pune geo-fence",
            "Our POS data shows 8% dip in walk-in conversions at FM-01 since yesterday",
        ],
    },
    {
        "id": "T2",
        "type": "weather",
        "severity": "medium",
        "confidence": 0.88,
        "title": "Heavy monsoon rain predicted for next 3 days",
        "summary": (
            "IMD has issued an Orange Alert for Pune district. Heavy to very heavy "
            "rainfall (115-204 mm) expected from Wednesday to Friday. Historical "
            "data shows 18% footfall decline during similar weather events."
        ),
        "detected_at": _ts(5),
        "source": "IMD Pune Weather API + internal footfall correlation model",
        "affected_stores": ["FM-01", "FM-02", "FM-03", "FM-04", "FM-05", "FM-06", "FM-07", "FM-08"],
        "affected_store_names": [
            "All 8 stores (Pune-wide event)",
        ],
        "estimated_revenue_impact_inr": -2_18_000,
        "estimated_revenue_impact_display": "-2.18L over 3 days",
        "historical_pattern": {
            "similar_events_analyzed": 14,
            "avg_footfall_decline_pct": -18.3,
            "avg_revenue_decline_pct": -14.7,
            "recovery_days": 2,
            "categories_boosted": ["Rainwear", "Umbrellas", "Waterproof Footwear"],
            "categories_hurt": ["Formal Wear", "Kids Outdoor", "Sunglasses"],
        },
        "data_signals": [
            "IMD Orange Alert for Pune: 115-204 mm rainfall predicted Wed-Fri",
            "Historical model: 14 similar events analyzed, avg footfall drop 18.3%",
            "Google Trends surge: 'raincoat pune' searches up 340% in last 24 hours",
        ],
    },
    {
        "id": "T3",
        "type": "inventory",
        "severity": "medium",
        "confidence": 0.96,
        "title": "340 units of Winter Jackets aging beyond 35 days",
        "summary": (
            "Winter Jacket SKUs across 5 stores have 340 units with average age "
            "of 38 days (threshold: 30 days). Carrying cost is accumulating at "
            "~Rs 850/day. Monsoon arrival will make these nearly unsellable for "
            "the next 4 months."
        ),
        "detected_at": _ts(8),
        "source": "Inventory aging engine + seasonal demand model",
        "affected_stores": ["FM-01", "FM-02", "FM-03", "FM-05", "FM-08"],
        "affected_store_names": [
            "FreshMart Koregaon Park",
            "FreshMart Viman Nagar",
            "FreshMart Hinjewadi",
            "FreshMart Baner",
            "FreshMart Aundh",
        ],
        "estimated_revenue_impact_inr": -5_78_000,
        "estimated_revenue_impact_display": "-5.78L (inventory write-off risk)",
        "inventory_breakdown": [
            {"sku": "WJ-001", "name": "Men's Quilted Puffer Jacket", "units": 85, "age_days": 42, "store": "FM-01", "unit_cost": 1700},
            {"sku": "WJ-002", "name": "Women's Wool Blend Overcoat", "units": 62, "age_days": 39, "store": "FM-02", "unit_cost": 2200},
            {"sku": "WJ-003", "name": "Unisex Fleece Hoodie", "units": 78, "age_days": 36, "store": "FM-05", "unit_cost": 1400},
            {"sku": "WJ-004", "name": "Kids' Padded Winter Jacket", "units": 55, "age_days": 35, "store": "FM-03", "unit_cost": 1100},
            {"sku": "WJ-005", "name": "Men's Leather Bomber Jacket", "units": 60, "age_days": 37, "store": "FM-08", "unit_cost": 1900},
        ],
        "daily_carrying_cost_inr": 850,
        "data_signals": [
            "340 units across 5 SKUs have exceeded 35-day aging threshold",
            "Seasonal demand model: Winter Jacket demand drops 92% once monsoon begins",
            "Carrying cost accumulating at Rs 850/day; total sunk cost already Rs 29,750",
            "Competitor clearance sales starting — window to recover value is 5-7 days",
        ],
    },
]


# ── AI Actions ────────────────────────────────────────────────────────────

_AI_ACTIONS = [
    {
        "id": "A1",
        "type": "promotion",
        "priority": "critical",
        "title": "Flash Sale: Winter Jackets at 25% Off",
        "description": (
            "Launch an immediate 3-day flash sale on all Winter Jacket SKUs across "
            "5 affected stores. Promote via SMS to 18,600 loyalty members, push "
            "notifications, and Instagram/Facebook geo-targeted ads."
        ),
        "addresses_threats": ["T3", "T1"],
        "affected_stores": ["FM-01", "FM-02", "FM-03", "FM-05", "FM-08"],
        "estimated_impact": {
            "units_cleared": 255,
            "revenue_recovered_inr": 4_33_500,
            "revenue_recovered_display": "4.33L",
            "margin_sacrifice_pct": 8.2,
            "inventory_health_improvement_pts": 15.5,
        },
        "execution_plan": [
            {"step": 1, "action": "Update POS pricing for 5 Winter Jacket SKUs across 5 stores", "time": "5 min (automated)"},
            {"step": 2, "action": "Trigger SMS blast to 18,600 loyalty members in Pune geo-fence", "time": "2 min (automated)"},
            {"step": 3, "action": "Deploy Instagram/Facebook carousel ads with geo-targeting", "time": "15 min (pre-built creative)"},
            {"step": 4, "action": "Update in-store signage via digital display network", "time": "Instant (IoT push)"},
            {"step": 5, "action": "Brief store managers via WhatsApp Business group", "time": "3 min"},
        ],
        "reasoning_chain": [
            {
                "step": "Observation",
                "detail": "340 Winter Jacket units aging >35 days across 5 stores. Carrying cost: Rs 850/day.",
            },
            {
                "step": "Context",
                "detail": (
                    "Monsoon onset in 3 days will make Winter Jackets nearly unsellable for 4 months. "
                    "Competitor Reliance Trends is running 40% off — our 25% is aggressive but "
                    "preserves more margin."
                ),
            },
            {
                "step": "Analysis",
                "detail": (
                    "Price elasticity model shows Winter Outerwear elasticity = -1.8. A 25% discount "
                    "should drive ~45% volume increase. At current stock levels, we project clearing "
                    "255 of 340 units (75%) in 3 days."
                ),
            },
            {
                "step": "Trade-off",
                "detail": (
                    "25% discount sacrifices Rs 1,08,375 in margin but recovers Rs 4,33,500 in "
                    "revenue vs. Rs 0 if jackets become dead stock. Net benefit: Rs 3,25,125. "
                    "Holding cost avoided: Rs 2,550 (3 days) + ~Rs 72,250 (85 remaining units "
                    "over 4-month monsoon)."
                ),
            },
            {
                "step": "Decision",
                "detail": "RECOMMEND: Execute flash sale immediately. Confidence: 94%.",
            },
        ],
        "confidence": 0.94,
        "regret_if_not_acted": "Rs 5.78L inventory write-off + Rs 72,250 carrying cost over monsoon",
    },
    {
        "id": "A2",
        "type": "replenishment",
        "priority": "high",
        "title": "Emergency Rainwear & Umbrella Stock-Up",
        "description": (
            "Increase Rainwear and Umbrella inventory at all 8 stores by placing "
            "an emergency order with existing supplier Varsha Rainwear Pvt Ltd. "
            "Redistribute excess stock from warehouse to high-footfall locations."
        ),
        "addresses_threats": ["T2"],
        "affected_stores": ["FM-01", "FM-02", "FM-03", "FM-04", "FM-05", "FM-06", "FM-07", "FM-08"],
        "estimated_impact": {
            "additional_revenue_inr": 3_85_000,
            "additional_revenue_display": "3.85L",
            "margin_on_rainwear_pct": 52.0,
            "units_to_order": 800,
            "delivery_timeline": "24 hours (express)",
        },
        "execution_plan": [
            {"step": 1, "action": "Auto-generate PO for 800 units (Raincoats, Umbrellas, Waterproof Bags)", "time": "2 min (automated)"},
            {"step": 2, "action": "Send PO to Varsha Rainwear via integrated supplier portal", "time": "Instant"},
            {"step": 3, "action": "Redistribute 120 existing Rainwear units from central warehouse", "time": "4 hours (logistics)"},
            {"step": 4, "action": "Update online catalog: feature Rainwear on homepage + app banner", "time": "10 min"},
            {"step": 5, "action": "Configure dynamic pricing: 10% premium on Umbrellas during peak rain hours", "time": "3 min (automated)"},
        ],
        "reasoning_chain": [
            {
                "step": "Observation",
                "detail": "IMD Orange Alert: 115-204 mm rainfall expected Wed-Fri in Pune district.",
            },
            {
                "step": "Context",
                "detail": (
                    "Historical analysis of 14 similar heavy-rain events shows Rainwear category "
                    "sales spike by 280-340%. Current inventory covers only ~35% of projected demand."
                ),
            },
            {
                "step": "Analysis",
                "detail": (
                    "Demand forecast model predicts 800+ Rainwear unit demand over 3 days. Current "
                    "stock: 280 units across all stores. Gap: ~520 units. Supplier Varsha Rainwear "
                    "can deliver 800 units within 24 hours on express terms (confirmed via API)."
                ),
            },
            {
                "step": "Trade-off",
                "detail": (
                    "Emergency order cost: Rs 2,84,000 (800 units at avg Rs 355). Projected revenue: "
                    "Rs 3,85,000 at avg selling price Rs 685 (52% margin). Risk: if rain is lighter "
                    "than forecast, ~200 unsold units carry forward (sellable within 2 weeks)."
                ),
            },
            {
                "step": "Decision",
                "detail": "RECOMMEND: Place emergency order + redistribute warehouse stock. Confidence: 88%.",
            },
        ],
        "confidence": 0.88,
        "regret_if_not_acted": "Rs 3.85L missed opportunity + customer dissatisfaction (stockouts on high-demand items)",
    },
    {
        "id": "A3",
        "type": "staff_reallocation",
        "priority": "medium",
        "title": "Smart Staff Reallocation: In-Store to Online",
        "description": (
            "Reduce in-store staff by 2 per store at the 4 lowest-footfall locations "
            "during rain days. Redeploy 8 staff to online order fulfillment, WhatsApp "
            "commerce support, and virtual styling consultations."
        ),
        "addresses_threats": ["T2"],
        "affected_stores": ["FM-04", "FM-06", "FM-07", "FM-08"],
        "estimated_impact": {
            "labor_cost_saved_inr": 18_400,
            "labor_cost_saved_display": "18,400/day",
            "online_revenue_uplift_inr": 1_24_000,
            "online_revenue_uplift_display": "1.24L over 3 days",
            "staff_utilization_improvement_pts": 15.2,
        },
        "execution_plan": [
            {"step": 1, "action": "Notify 4 store managers via WhatsApp Business: adjusted rosters for Wed-Fri", "time": "5 min"},
            {"step": 2, "action": "Assign 4 staff to online order processing and dispatch", "time": "Roster update"},
            {"step": 3, "action": "Assign 2 staff to WhatsApp Commerce chat support (trained last month)", "time": "Roster update"},
            {"step": 4, "action": "Assign 2 staff to virtual styling video calls (premium customers)", "time": "Roster update"},
            {"step": 5, "action": "Enable 'Rain Day Delivery' badge on app — free delivery for orders above Rs 999", "time": "5 min (config change)"},
        ],
        "reasoning_chain": [
            {
                "step": "Observation",
                "detail": "Footfall predicted to drop 18% across all stores during heavy rain period (Wed-Fri).",
            },
            {
                "step": "Context",
                "detail": (
                    "Historical data: during heavy rain, in-store staff utilization drops to 55-60%. "
                    "Meanwhile, online orders typically surge 45% as customers shift to digital channels."
                ),
            },
            {
                "step": "Analysis",
                "detail": (
                    "Stores FM-04 (Kothrud), FM-06 (Wakad), FM-07 (Hadapsar), FM-08 (Aundh) have "
                    "the lowest predicted footfall. Reducing 2 staff each frees 8 team members. "
                    "Online team capacity increases by 67%, enabling same-day delivery and "
                    "WhatsApp-based assisted selling."
                ),
            },
            {
                "step": "Trade-off",
                "detail": (
                    "Risk: occasional in-store customer may face longer wait. Mitigation: maintain "
                    "minimum 11 staff per store (above service threshold of 10). Net benefit: "
                    "Rs 1.24L additional online revenue + Rs 55,200 labor cost savings over 3 days."
                ),
            },
            {
                "step": "Decision",
                "detail": "RECOMMEND: Redeploy 8 staff from low-footfall stores to online channels. Confidence: 91%.",
            },
        ],
        "confidence": 0.91,
        "regret_if_not_acted": "Rs 1.24L missed online revenue + 8 idle staff for 3 days (Rs 55,200 wasted labor)",
    },
    {
        "id": "A4",
        "type": "price_match",
        "priority": "high",
        "title": "Selective Price Match on 5 Overlap Products vs Reliance",
        "description": (
            "Match Reliance Trends' prices on exactly 5 high-visibility overlap "
            "products at FM-01 (Koregaon Park) and FM-05 (Baner) only. Maintain "
            "premium pricing on remaining catalog to protect overall margin."
        ),
        "addresses_threats": ["T1"],
        "affected_stores": ["FM-01", "FM-05"],
        "estimated_impact": {
            "customers_retained": 380,
            "revenue_protected_inr": 2_85_000,
            "revenue_protected_display": "2.85L/week",
            "margin_sacrifice_inr": 47_600,
            "margin_sacrifice_display": "47,600",
            "net_benefit_inr": 2_37_400,
            "net_benefit_display": "2.37L/week",
        },
        "price_adjustments": [
            {
                "product": "Men's Cotton Kurta Set",
                "current_price": 1899,
                "competitor_price": 1139,
                "new_price": 1149,
                "margin_impact": -750,
                "rationale": "Hero product — highest footfall driver. Must match.",
            },
            {
                "product": "Women's Printed Palazzo Pants",
                "current_price": 1299,
                "competitor_price": 779,
                "new_price": 789,
                "margin_impact": -510,
                "rationale": "Top seller for women's segment. Price-sensitive buyers will switch.",
            },
            {
                "product": "Unisex Denim Jacket",
                "current_price": 2499,
                "competitor_price": 1499,
                "new_price": 1499,
                "margin_impact": -1000,
                "rationale": "Trending item. High social media visibility — losing here damages brand perception.",
            },
            {
                "product": "Men's Formal Shirt (Cotton Blend)",
                "current_price": 1599,
                "competitor_price": 959,
                "new_price": 969,
                "margin_impact": -630,
                "rationale": "Office-wear staple. Koregaon Park clientele buys in multiples.",
            },
            {
                "product": "Women's Embroidered Kurti",
                "current_price": 1199,
                "competitor_price": 719,
                "new_price": 729,
                "margin_impact": -470,
                "rationale": "Entry-level product. Price match here prevents new customer loss.",
            },
        ],
        "reasoning_chain": [
            {
                "step": "Observation",
                "detail": (
                    "Reliance Trends offering 40% flat discount at 2 locations within 3 km of our "
                    "premium stores FM-01 and FM-05."
                ),
            },
            {
                "step": "Context",
                "detail": (
                    "POS data shows 8% dip in walk-in conversions at FM-01 since yesterday. "
                    "Google Maps foot-traffic up 35% at nearby Reliance Trends. Social media: "
                    "1,200+ geo-fenced mentions of their sale."
                ),
            },
            {
                "step": "Analysis",
                "detail": (
                    "Our product overlap with Reliance Trends is only 23 SKUs out of 1,800+. "
                    "Price elasticity model identifies 5 'anchor products' with highest cross-shopping "
                    "probability. Matching only these 5 protects footfall while limiting margin sacrifice "
                    "to Rs 47,600/week (vs Rs 2.85L revenue at risk)."
                ),
            },
            {
                "step": "Trade-off",
                "detail": (
                    "Full price match across all 23 overlap SKUs would cost Rs 1.84L/week in margin. "
                    "Selective 5-product match costs only Rs 47,600/week but retains ~85% of at-risk "
                    "customers. Our premium on remaining products actually reinforces quality perception."
                ),
            },
            {
                "step": "Decision",
                "detail": (
                    "RECOMMEND: Selective price match on 5 anchor products at 2 stores only. "
                    "Confidence: 92%."
                ),
            },
        ],
        "confidence": 0.92,
        "regret_if_not_acted": "Rs 2.85L/week revenue loss as customers migrate to Reliance Trends",
    },
]


# ── Story Stages ──────────────────────────────────────────────────────────

def _build_stages() -> list[dict]:
    """Construct the 5-stage demo story."""
    return [
        # ── Stage 1: Normal Operations ──
        {
            "id": 1,
            "title": "Normal Operations",
            "subtitle": "Monday Morning at FreshMart Fashion",
            "icon": "sun",
            "description": (
                "It's Monday morning. Ravi opens his Retail Brain OS dashboard over chai. "
                "All 8 FreshMart Fashion stores are running normally. Weekend numbers look "
                "decent — the Koregaon Park flagship had a strong Saturday. The AI is quietly "
                "monitoring 47 data streams across POS, weather, competitors, social media, "
                "and inventory sensors."
            ),
            "narrative": (
                "Ravi Kulkarni has been running FreshMart Fashion for 12 years. What started "
                "as a single shop in Kothrud has grown to 8 stores across Pune, serving 42,000 "
                "customers. Last month he deployed Retail Brain OS — and today, for the first "
                "time, the AI is about to prove its worth."
            ),
            "timestamp": _ts(0),
            "duration_label": "9:00 AM",
            "kpis": _KPI_BEFORE,
            "data_streams_active": 47,
            "alerts_active": 0,
            "mood": "calm",
            "background_processes": [
                "POS transaction ingestion: real-time (8 stores)",
                "Weather API polling: every 15 minutes",
                "Competitor price scraping: every 2 hours",
                "Social media sentiment: continuous NLP pipeline",
                "Inventory aging engine: hourly recalculation",
                "Demand forecasting: daily re-training at 6 AM",
                "Customer churn model: weekly re-scoring (last run: Sunday 11 PM)",
            ],
        },

        # ── Stage 2: Threats Detected ──
        {
            "id": 2,
            "title": "Threats Detected",
            "subtitle": "AI Identifies 3 Simultaneous Risks",
            "icon": "alert-triangle",
            "description": (
                "Within 12 minutes, Retail Brain OS detects three converging threats. "
                "The AI doesn't just flag them individually — it understands they're "
                "interconnected and compound each other's impact."
            ),
            "narrative": (
                "Ravi's phone buzzes. A single, clear notification: 'FreshMart Alert: 3 "
                "converging threats detected. Combined revenue risk: Rs 9.38L. AI response "
                "ready for your review.' He puts down his chai and opens the dashboard."
            ),
            "timestamp": _ts(12),
            "duration_label": "9:12 AM",
            "kpis": _KPI_BEFORE,
            "threats": _THREATS,
            "threat_summary": {
                "total_threats": 3,
                "combined_revenue_risk_inr": 9_38_000,
                "combined_revenue_risk_display": "9.38L",
                "threat_correlation": (
                    "These threats are interconnected: the monsoon (T2) will accelerate the "
                    "Winter Jacket problem (T3) by making them unsellable for 4 months. "
                    "The competitor sale (T1) means our price-sensitive customers have an "
                    "alternative — we can't afford to lose them during a low-footfall period."
                ),
                "time_to_act": "48 hours before monsoon hits. Competitor sale already live.",
                "ai_message": (
                    "I've identified 3 threats that compound each other. If we act within "
                    "24 hours, we can convert 2 of the 3 threats into opportunities. "
                    "Coordinated response is ready for your review."
                ),
            },
            "alerts_active": 3,
            "mood": "urgent",
        },

        # ── Stage 3: AI Prepares Response ──
        {
            "id": 3,
            "title": "AI Prepares Response",
            "subtitle": "Coordinated 4-Action Battle Plan",
            "icon": "brain",
            "description": (
                "Retail Brain OS doesn't just detect problems — it prepares a fully "
                "coordinated response. Four actions, each with complete reasoning chains, "
                "execution plans, and impact projections. Every action addresses one or "
                "more threats, and they work together as a system."
            ),
            "narrative": (
                "Ravi sees the AI's battle plan laid out on his dashboard. Four cards, each "
                "with a green 'Approve' button. For each action, he can expand the full "
                "reasoning chain — every data point, every trade-off, every number. 'This "
                "would have taken my team 2 days to figure out,' he thinks. 'The AI did "
                "it in 12 minutes.'"
            ),
            "timestamp": _ts(14),
            "duration_label": "9:14 AM",
            "kpis": _KPI_BEFORE,
            "actions": _AI_ACTIONS,
            "action_summary": {
                "total_actions": 4,
                "total_projected_benefit_inr": 12_30_400,
                "total_projected_benefit_display": "12.30L",
                "total_margin_cost_inr": 1_55_975,
                "total_margin_cost_display": "1.56L",
                "net_benefit_inr": 10_74_425,
                "net_benefit_display": "10.74L",
                "execution_time": "Under 25 minutes (mostly automated)",
                "synergies": [
                    "Winter Jacket flash sale (A1) doubles as competitive response — our 25% off "
                    "attracts deal-seekers who might go to Reliance for 40% off on their items",
                    "Rainwear stock-up (A2) + staff reallocation (A3) together create a 'Rain Day "
                    "Shopping Experience' — online orders fulfilled faster with extra staff",
                    "Price match (A4) + flash sale (A1) together give customers two reasons to "
                    "visit FreshMart instead of Reliance — competitive prices AND exclusive deals",
                ],
            },
            "reasoning": [
                "AI analyzed 47 data streams and cross-referenced 3 threats in 12 minutes",
                "Price elasticity model (-1.8 for Winter Outerwear) informed discount depth",
                "Historical monsoon data (14 events) predicted exact footfall decline pattern",
                "Competitor overlap analysis narrowed price match to 5 highest-impact products",
                "Staff utilization model identified 8 redeployable staff without service risk",
                "Monte Carlo simulation (1,000 runs) validated combined strategy: 89% probability "
                "of positive ROI even in worst-case weather scenario",
            ],
            "alerts_active": 3,
            "mood": "strategic",
        },

        # ── Stage 4: Human Approves ──
        {
            "id": 4,
            "title": "Human Approves",
            "subtitle": "Ravi Reviews and Approves with One Click",
            "icon": "check-circle",
            "description": (
                "Retail Brain OS follows the 'AI proposes, human disposes' principle. "
                "Ravi reviews each action's reasoning, makes one small adjustment, and "
                "approves the entire plan. Total decision time: 3 minutes."
            ),
            "narrative": (
                "Ravi scans each action card. The reasoning is transparent — he can see "
                "exactly why the AI recommends 25% off (not 30%, not 20%). He tweaks one "
                "thing: adds a 'Buy 2, Get Extra 5% Off' rider on the Winter Jackets to "
                "push multi-unit purchases. Then he hits 'Approve All'. The AI executes "
                "across 8 stores, 18,600 loyalty members, and 4 digital channels in under "
                "90 seconds."
            ),
            "timestamp": _ts(17),
            "duration_label": "9:17 AM",
            "kpis": _KPI_BEFORE,
            "approved_actions": [
                {
                    "action_id": "A1",
                    "title": "Flash Sale: Winter Jackets at 25% Off",
                    "status": "approved_with_modification",
                    "modification": "Added 'Buy 2, Get Extra 5% Off' rider to push multi-unit sales",
                    "approved_at": _ts(16),
                },
                {
                    "action_id": "A2",
                    "title": "Emergency Rainwear & Umbrella Stock-Up",
                    "status": "approved",
                    "modification": None,
                    "approved_at": _ts(16),
                },
                {
                    "action_id": "A3",
                    "title": "Smart Staff Reallocation: In-Store to Online",
                    "status": "approved",
                    "modification": None,
                    "approved_at": _ts(17),
                },
                {
                    "action_id": "A4",
                    "title": "Selective Price Match on 5 Overlap Products",
                    "status": "approved",
                    "modification": None,
                    "approved_at": _ts(17),
                },
            ],
            "approval_summary": {
                "total_actions": 4,
                "approved": 3,
                "approved_with_modification": 1,
                "rejected": 0,
                "review_time_seconds": 180,
                "review_time_display": "3 minutes",
                "human_value_added": (
                    "Ravi's 'Buy 2' modification is expected to increase average order "
                    "value by 18% on Winter Jacket purchases — something the AI's elasticity "
                    "model didn't explicitly optimize for but the human's retail instinct caught."
                ),
            },
            "execution_status": {
                "pos_price_updates": {"status": "completed", "time": "4 seconds", "stores": 8},
                "sms_campaign": {"status": "completed", "time": "12 seconds", "recipients": 18_600},
                "social_ads": {"status": "deployed", "time": "82 seconds", "platforms": ["Instagram", "Facebook"]},
                "supplier_po": {"status": "sent", "time": "3 seconds", "supplier": "Varsha Rainwear Pvt Ltd"},
                "staff_notifications": {"status": "sent", "time": "6 seconds", "managers_notified": 4},
                "online_catalog_update": {"status": "completed", "time": "18 seconds", "changes": 12},
            },
            "alerts_active": 3,
            "mood": "decisive",
        },

        # ── Stage 5: Execution & Results ──
        {
            "id": 5,
            "title": "Execution & Results",
            "subtitle": "72 Hours Later: Threats Neutralized",
            "icon": "trophy",
            "description": (
                "Three days later, the results are in. Despite heavy monsoon rain and "
                "aggressive competitor pricing, FreshMart Fashion didn't just survive — "
                "it turned threats into opportunities. Revenue is UP 24.1% compared to "
                "the projected scenario without AI intervention."
            ),
            "narrative": (
                "It's Thursday evening. The rain is still pouring but Ravi is smiling at "
                "his dashboard. The Winter Jackets are 75% cleared. Rainwear is flying off "
                "shelves. Online orders tripled. The Reliance Trends sale barely dented his "
                "numbers. His message to the team WhatsApp group: 'This AI thing... it works. "
                "Rs 10.74L saved in one play. Buy the team samosas.'\n\n"
                "Total time Ravi spent: 3 minutes approving + 1 small tweak.\n"
                "Total value created: Rs 10.74 Lakhs in protected and captured revenue."
            ),
            "timestamp": _ts(4320),  # 72 hours later
            "duration_label": "Thursday 9:00 AM (72 hours later)",
            "kpis": _KPI_AFTER,
            "kpi_improvement": _KPI_DELTA,
            "results": {
                "winter_jacket_clearance": {
                    "label": "Winter Jacket Clearance",
                    "units_sold": 255,
                    "units_remaining": 85,
                    "revenue_recovered_inr": 4_33_500,
                    "revenue_recovered_display": "4.33L",
                    "avg_units_per_transaction": 1.7,
                    "buy_2_uptake_pct": 34.0,
                    "human_modification_impact": (
                        "Ravi's 'Buy 2' rider drove 34% multi-unit purchases — adding Rs 52,000 "
                        "in incremental revenue that the original AI plan didn't project."
                    ),
                },
                "rainwear_performance": {
                    "label": "Rainwear & Umbrella Sales",
                    "units_sold": 680,
                    "revenue_inr": 4_65_800,
                    "revenue_display": "4.66L",
                    "margin_pct": 52.0,
                    "stockout_avoided": True,
                    "supplier_delivery": "On time — 22 hours from PO to shelf",
                },
                "online_channel": {
                    "label": "Online Channel Surge",
                    "orders_before": 42,
                    "orders_after": 138,
                    "growth_pct": 228.6,
                    "revenue_inr": 2_94_000,
                    "revenue_display": "2.94L",
                    "avg_delivery_time": "2.4 hours (same-day)",
                    "whatsapp_conversions": 47,
                    "virtual_styling_sessions": 12,
                },
                "competitor_response": {
                    "label": "Competitor Defense",
                    "footfall_retained_pct": 87.0,
                    "customers_retained": 380,
                    "revenue_protected_inr": 2_85_000,
                    "revenue_protected_display": "2.85L",
                    "brand_perception": "Maintained — customers appreciated price match + quality",
                },
                "staff_efficiency": {
                    "label": "Staff Reallocation Impact",
                    "utilization_before_pct": 74.0,
                    "utilization_after_pct": 89.2,
                    "labor_saved_inr": 55_200,
                    "labor_saved_display": "55,200",
                    "online_team_satisfaction": "High — staff enjoyed the variety and tips from virtual styling",
                },
            },
            "headline_metrics": [
                {
                    "label": "Revenue Impact",
                    "value": "+24.1%",
                    "detail": "Rs 6.38L/day vs projected Rs 5.14L/day",
                    "color": "green",
                },
                {
                    "label": "Threats Neutralized",
                    "value": "3/3",
                    "detail": "Competitor, Weather, Inventory — all addressed",
                    "color": "green",
                },
                {
                    "label": "Inventory Health",
                    "value": "86.7%",
                    "detail": "Up from 71.2% — 255 slow-moving units cleared",
                    "color": "green",
                },
                {
                    "label": "Online Orders",
                    "value": "+229%",
                    "detail": "42 to 138 orders — staff reallocation paid off",
                    "color": "green",
                },
                {
                    "label": "Ravi's Time Spent",
                    "value": "3 min",
                    "detail": "Review, tweak, approve — the AI did the rest",
                    "color": "cyan",
                },
                {
                    "label": "Net Value Created",
                    "value": "Rs 10.74L",
                    "detail": "Revenue protected + captured minus margin cost",
                    "color": "gold",
                },
            ],
            "alerts_active": 0,
            "mood": "triumphant",
            "epilogue": (
                "What would have taken Ravi's team 2 days of spreadsheets, phone calls, "
                "and gut-feel decisions was accomplished in 3 minutes of informed review. "
                "The AI didn't replace Ravi — it amplified him. His 12 years of retail "
                "instinct (the 'Buy 2' tweak) combined with the AI's ability to process "
                "47 data streams in real-time created an outcome neither could achieve alone.\n\n"
                "This is Retail Brain OS: AI that sees what humans can't, humans who decide "
                "what AI shouldn't."
            ),
        },
    ]


# ── Public API ────────────────────────────────────────────────────────────

def get_demo_stages() -> list[dict]:
    """Return all 5 story stages with full detail.

    Returns a list of stage dicts ordered by stage ID. Each stage contains
    its narrative, KPIs, and stage-specific data (threats, actions, results).
    """
    return _build_stages()


def get_demo_stage(stage_id: int) -> dict | None:
    """Return a single story stage by ID (1-5).

    Args:
        stage_id: Integer from 1 to 5 identifying the story stage.

    Returns:
        The stage dict with full detail, or None if stage_id is out of range.
    """
    stages = _build_stages()
    for stage in stages:
        if stage["id"] == stage_id:
            return stage
    return None


def get_demo_kpi_comparison() -> dict:
    """Return before/after KPI comparison showing AI impact.

    Returns a dict with 'before', 'after', and 'delta' sections, plus a
    human-readable summary of the most impactful changes.
    """
    return {
        "before": _KPI_BEFORE,
        "after": _KPI_AFTER,
        "delta": _KPI_DELTA,
        "comparison_period": {
            "before_label": "Monday (Pre-AI Intervention)",
            "after_label": "Thursday (72 Hours Post-Intervention)",
            "duration_hours": 72,
        },
        "summary": [
            {
                "metric": "Daily Revenue",
                "before": "Rs 5.14L",
                "after": "Rs 6.38L",
                "change": "+24.1%",
                "verdict": "Despite 18% footfall drop from monsoon, revenue increased through channel shift and promotions",
            },
            {
                "metric": "Inventory Health",
                "before": "71.2%",
                "after": "86.7%",
                "change": "+15.5 pts",
                "verdict": "255 slow-moving Winter Jacket units cleared before monsoon made them dead stock",
            },
            {
                "metric": "Online Order Share",
                "before": "12.5%",
                "after": "21.3%",
                "change": "+8.8 pts",
                "verdict": "Staff reallocation and Rain Day Delivery drove 229% online order growth",
            },
            {
                "metric": "Staff Utilization",
                "before": "74.0%",
                "after": "89.2%",
                "change": "+15.2 pts",
                "verdict": "Smart reallocation eliminated idle time — staff worked where demand was",
            },
            {
                "metric": "Gross Margin",
                "before": "38.4%",
                "after": "36.1%",
                "change": "-2.3 pts",
                "verdict": "Small margin sacrifice from discounts — more than offset by volume and revenue gains",
            },
            {
                "metric": "Customer Satisfaction",
                "before": "4.1/5",
                "after": "4.4/5",
                "change": "+0.3 pts",
                "verdict": "Fast delivery, competitive pricing, and in-stock Rainwear drove positive reviews",
            },
        ],
        "bottom_line": {
            "net_value_created_inr": 10_74_425,
            "net_value_created_display": "Rs 10.74L",
            "roi_on_ai_platform": "34x (weekly subscription cost: Rs 31,500)",
            "human_time_invested": "3 minutes",
            "traditional_time_estimate": "2 days (spreadsheets, calls, meetings)",
            "time_saved": "~15.9 hours",
        },
    }


def advance_demo(current_stage: int) -> dict:
    """Simulate advancing from the current stage to the next.

    Args:
        current_stage: The stage ID the user is currently viewing (1-5).

    Returns:
        A dict with the next stage data, a transition message, and metadata
        about what changed between stages. Returns an error dict if the
        current stage is already the last one.
    """
    if current_stage < 1 or current_stage > 5:
        return {
            "error": True,
            "message": f"Invalid stage ID: {current_stage}. Must be between 1 and 5.",
        }

    if current_stage == 5:
        return {
            "error": False,
            "completed": True,
            "message": "The demo story is complete. Ravi's FreshMart Fashion successfully navigated all 3 threats.",
            "current_stage": 5,
            "next_stage": None,
            "cta": "Explore the full Retail Brain OS dashboard to see these capabilities live.",
            "replay_available": True,
        }

    next_stage_id = current_stage + 1
    next_stage = get_demo_stage(next_stage_id)

    transitions = {
        1: {
            "transition_message": "The calm before the storm. Retail Brain OS has been silently monitoring 47 data streams...",
            "dramatic_pause_ms": 2000,
            "sound_cue": "alert_chime",
            "animation": "threat_radar_pulse",
        },
        2: {
            "transition_message": "Three threats. Twelve minutes. Zero panic. The AI is already working on a coordinated response...",
            "dramatic_pause_ms": 3000,
            "sound_cue": "processing_hum",
            "animation": "neural_network_thinking",
        },
        3: {
            "transition_message": "The battle plan is ready. Now it needs the one thing AI can't provide: human judgment...",
            "dramatic_pause_ms": 2000,
            "sound_cue": "decision_chime",
            "animation": "approval_buttons_glow",
        },
        4: {
            "transition_message": "Approved. Executing across 8 stores, 18,600 customers, 4 channels. Fast forward 72 hours...",
            "dramatic_pause_ms": 4000,
            "sound_cue": "time_warp",
            "animation": "clock_fast_forward",
        },
    }

    return {
        "error": False,
        "completed": False,
        "current_stage": current_stage,
        "next_stage": next_stage,
        "transition": transitions.get(current_stage, {}),
        "progress_pct": round((next_stage_id / 5) * 100),
        "stages_remaining": 5 - next_stage_id,
    }


def get_demo_profile() -> dict:
    """Return Ravi's retailer profile for the demo story.

    Returns the full profile dict including personal info, company details,
    store list, tech stack, and the human quote that anchors the narrative.
    """
    return _RETAILER_PROFILE

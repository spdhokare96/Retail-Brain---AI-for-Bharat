"""Autonomous Action Engine — Retail Brain OS core differentiator.

Analyzes retail data signals and generates executable action cards with full
reasoning chains. Each action card contains a transparent chain-of-thought
so managers can understand *why* the system recommends an action, inspect
every data point, and approve/reject with confidence.

Actions are stored in a module-level list (simulating a persistent store)
and exposed through simple CRUD helpers consumed by the API layer.
"""

import random
from datetime import datetime, timedelta
from typing import Literal
from uuid import uuid4

# ---------------------------------------------------------------------------
# Type aliases
# ---------------------------------------------------------------------------
ActionType = Literal[
    "purchase_order",
    "promotion_draft",
    "price_change",
    "replenishment",
    "staff_allocation",
    "store_alert",
]

Priority = Literal["critical", "high", "medium", "low"]
Status = Literal["pending", "approved", "rejected", "executed"]

# ---------------------------------------------------------------------------
# In-memory action store (simulates DB table)
# ---------------------------------------------------------------------------
_action_store: list[dict] = []
_initialized: bool = False


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _uid() -> str:
    """Short unique id prefixed with ACT-."""
    return f"ACT-{uuid4().hex[:8].upper()}"


def _now() -> datetime:
    return datetime.utcnow()


def _make_action(
    action_type: ActionType,
    priority: Priority,
    title: str,
    description: str,
    reasoning_chain: list[dict],
    expected_impact: dict,
    prepared_execution: dict,
    category: str,
    affected_stores: list[str],
    affected_products: list[str],
    expires_hours: int = 48,
) -> dict:
    """Build a fully-formed action card dict."""
    now = _now()
    return {
        "id": _uid(),
        "type": action_type,
        "priority": priority,
        "status": "pending",
        "title": title,
        "description": description,
        "reasoning_chain": reasoning_chain,
        "expected_impact": expected_impact,
        "prepared_execution": prepared_execution,
        "created_at": now.isoformat(),
        "expires_at": (now + timedelta(hours=expires_hours)).isoformat(),
        "category": category,
        "affected_stores": affected_stores,
        "affected_products": affected_products,
    }


# ---------------------------------------------------------------------------
# Scenario generators — each returns one action card
# ---------------------------------------------------------------------------

def _slow_moving_inventory_promotion() -> dict:
    """Slow-moving inventory detected -> promotion draft."""
    return _make_action(
        action_type="promotion_draft",
        priority="high",
        title="Clear Slow-Moving Woollen Scarves via Flash Sale",
        description=(
            "Woollen Scarves (SKU WS-2241) have been sitting at 1,820 units "
            "across 15 stores with a sell-through rate of only 0.6 units/day/store "
            "since the winter markdown cycle ended. A targeted 3-day flash sale at "
            "30% off is recommended to free up shelf space before the spring "
            "collection arrives."
        ),
        reasoning_chain=[
            {
                "step_number": 1,
                "observation": "Woollen Scarves inventory stands at 1,820 units across 15 stores",
                "logic": "Current sell-through rate is 0.6 units/day/store",
                "data_point": "inventory_days_remaining = 202.2",
            },
            {
                "step_number": 2,
                "observation": "Spring collection planogram drops in 22 days",
                "logic": "Shelf space must be freed; holding cost is Rs.3.40/unit/day",
                "data_point": "holding_cost_to_date = Rs.12,376",
            },
            {
                "step_number": 3,
                "observation": "Historical flash-sale lift for knitwear is 5.8x baseline",
                "logic": "A 30% discount should move ~900 units in 3 days",
                "data_point": "projected_sell_through = 900 units",
            },
            {
                "step_number": 4,
                "observation": "Average margin on woollen scarves is 54%",
                "logic": "At 30% discount, net margin is still 24% — better than dead-stock write-off",
                "data_point": "net_margin_after_discount = 24%",
            },
        ],
        expected_impact={
            "revenue_impact": "+Rs.4,86,000 over 3 days",
            "cost_impact": "Rs.18,200 in promotional signage and digital ads",
            "risk_level": "low",
            "confidence": 0.82,
        },
        prepared_execution={
            "discount_percent": 30,
            "sale_duration_days": 3,
            "target_skus": ["WS-2241"],
            "channel": "omnichannel",
            "notification_segments": ["bargain_hunters", "winter_loyalists"],
            "signage_required": True,
        },
        category="Accessories",
        affected_stores=[
            "Mumbai - Andheri", "Mumbai - Bandra", "Delhi - Connaught Place",
            "Delhi - Saket", "Bengaluru - Indiranagar", "Bengaluru - Koramangala",
            "Hyderabad - Jubilee Hills", "Chennai - T Nagar",
            "Pune - Koregaon Park", "Kolkata - Park Street",
            "Ahmedabad - SG Highway", "Jaipur - MI Road",
            "Lucknow - Hazratganj", "Chandigarh - Sector 17", "Kochi - MG Road",
        ],
        affected_products=["Woollen Scarves (WS-2241)"],
        expires_hours=36,
    )


def _stockout_risk_replenishment() -> dict:
    """Stockout risk detected -> replenishment plan."""
    return _make_action(
        action_type="replenishment",
        priority="critical",
        title="Urgent Replenishment: Linen Shirts Stockout Risk Before Summer Peak",
        description=(
            "Linen Shirts (SKU LS-1087) inventory is at 340 units across 12 stores "
            "with a current sell-through of 2.1 units/day/store. Summer season "
            "starts in 18 days and historical data projects a 3.2x demand multiplier. "
            "Supplier lead time is 21 days — an expedited order must be placed today "
            "to avoid a stockout during peak weeks."
        ),
        reasoning_chain=[
            {
                "step_number": 1,
                "observation": "Linen Shirts inventory at 340 units across 12 stores",
                "logic": "Current sell-through rate is 2.1 units/day/store",
                "data_point": "inventory_days = 13.5",
            },
            {
                "step_number": 2,
                "observation": "Summer season starts in 18 days",
                "logic": "Historical data shows 3.2x demand multiplier for linen in summer",
                "data_point": "projected_demand = 6.7 units/day/store",
            },
            {
                "step_number": 3,
                "observation": "Lead time from supplier is 21 days",
                "logic": "Must order now to avoid stockout during peak",
                "data_point": "stockout_probability = 0.78",
            },
            {
                "step_number": 4,
                "observation": "Margin on linen shirts is 42%",
                "logic": "Can afford expedited shipping at Rs.45/unit premium",
                "data_point": "net_margin_after_expedite = 38%",
            },
        ],
        expected_impact={
            "revenue_impact": "+Rs.14,20,000 protected over 30-day peak",
            "cost_impact": "Rs.54,000 expedited shipping premium",
            "risk_level": "critical",
            "confidence": 0.91,
        },
        prepared_execution={
            "order_quantity": 1200,
            "sku": "LS-1087",
            "supplier": "Linen House Textiles Pvt Ltd",
            "shipping_mode": "expedited_air",
            "unit_cost": 680,
            "total_order_value": "Rs.8,16,000",
            "expected_delivery_date": (_now() + timedelta(days=14)).strftime("%Y-%m-%d"),
            "distribution_plan": {
                "Mumbai": 200, "Delhi": 200, "Bengaluru": 150,
                "Hyderabad": 120, "Chennai": 100, "Pune": 80,
                "Kolkata": 80, "Ahmedabad": 70, "Jaipur": 60,
                "Lucknow": 50, "Chandigarh": 50, "Kochi": 40,
            },
        },
        category="Menswear",
        affected_stores=[
            "Mumbai - Andheri", "Delhi - Connaught Place", "Bengaluru - Indiranagar",
            "Hyderabad - Jubilee Hills", "Chennai - T Nagar", "Pune - Koregaon Park",
            "Kolkata - Park Street", "Ahmedabad - SG Highway", "Jaipur - MI Road",
            "Lucknow - Hazratganj", "Chandigarh - Sector 17", "Kochi - MG Road",
        ],
        affected_products=["Linen Shirts (LS-1087)"],
        expires_hours=24,
    )


def _competitor_price_undercut() -> dict:
    """Competitor price undercut detected -> price change proposal."""
    return _make_action(
        action_type="price_change",
        priority="high",
        title="Competitive Price Adjustment: Cotton Chinos Undercut by Rival Chain",
        description=(
            "Competitor monitoring detected that FashionMart has dropped their "
            "equivalent cotton chinos (comparable quality tier) from Rs.1,999 to "
            "Rs.1,599 across online and offline channels. Our current price of "
            "Rs.1,899 is now 18.8% higher. Price-sensitive segments account for "
            "38% of chinos revenue. A tactical reduction to Rs.1,699 is proposed "
            "to stay within competitive range while preserving margin."
        ),
        reasoning_chain=[
            {
                "step_number": 1,
                "observation": "FashionMart cotton chinos now priced at Rs.1,599 (was Rs.1,999)",
                "logic": "This is a 20% reduction, likely a seasonal clearing strategy",
                "data_point": "competitor_price_delta = -Rs.400",
            },
            {
                "step_number": 2,
                "observation": "Our cotton chinos (SKU CC-3340) priced at Rs.1,899",
                "logic": "We are now 18.8% more expensive than closest competitor",
                "data_point": "price_gap = Rs.300 (18.8%)",
            },
            {
                "step_number": 3,
                "observation": "Price elasticity for this category is -1.6",
                "logic": "A 10.5% price cut to Rs.1,699 should boost units sold by ~16.8%",
                "data_point": "estimated_unit_lift = 16.8%",
            },
            {
                "step_number": 4,
                "observation": "Our cost-per-unit is Rs.820",
                "logic": "At Rs.1,699, gross margin is 51.7% vs current 56.8%",
                "data_point": "new_gross_margin = 51.7%",
            },
            {
                "step_number": 5,
                "observation": "Price-sensitive segment drives 38% of chinos revenue",
                "logic": "Without adjustment, projected revenue loss is Rs.3,10,000/month",
                "data_point": "revenue_at_risk = Rs.3,10,000",
            },
        ],
        expected_impact={
            "revenue_impact": "Protects Rs.3,10,000/month; net gain Rs.48,000 from volume lift",
            "cost_impact": "Margin erosion of Rs.200/unit on existing volume",
            "risk_level": "medium",
            "confidence": 0.76,
        },
        prepared_execution={
            "sku": "CC-3340",
            "current_price": 1899,
            "new_price": 1699,
            "discount_equivalent_percent": 10.5,
            "effective_from": (_now() + timedelta(days=1)).strftime("%Y-%m-%d"),
            "channels": ["in_store", "website", "app"],
            "review_date": (_now() + timedelta(days=21)).strftime("%Y-%m-%d"),
        },
        category="Menswear",
        affected_stores=[
            "Mumbai - Andheri", "Mumbai - Bandra", "Delhi - Connaught Place",
            "Delhi - Saket", "Bengaluru - Indiranagar", "Bengaluru - Koramangala",
            "Hyderabad - Jubilee Hills", "Chennai - T Nagar",
        ],
        affected_products=["Cotton Chinos (CC-3340)"],
        expires_hours=48,
    )


def _weather_impact_staff_reallocation() -> dict:
    """Weather forecast impact -> staff reallocation."""
    return _make_action(
        action_type="staff_allocation",
        priority="medium",
        title="Staff Reallocation: Heavy Rainfall Forecast for Mumbai Region",
        description=(
            "IMD forecast predicts heavy to very heavy rainfall (120-200 mm) in "
            "Mumbai over the next 3 days. Historical data shows a 35% drop in "
            "footfall during such events at Mumbai stores, while online order "
            "volume spikes 62%. Recommend shifting 4 floor staff per store to "
            "online order fulfillment and click-and-collect roles."
        ),
        reasoning_chain=[
            {
                "step_number": 1,
                "observation": "IMD issues orange alert for Mumbai — 120-200 mm rainfall predicted",
                "logic": "Historical correlation: heavy rain reduces in-store footfall by 35%",
                "data_point": "expected_footfall_reduction = 35%",
            },
            {
                "step_number": 2,
                "observation": "Online orders spike during Mumbai monsoon events",
                "logic": "Last 3 comparable events showed 62% average increase in online volume",
                "data_point": "projected_online_order_increase = 62%",
            },
            {
                "step_number": 3,
                "observation": "Current staffing: 12 floor staff per Mumbai store",
                "logic": "With 35% less footfall, 8 floor staff can handle in-store demand",
                "data_point": "surplus_floor_staff_per_store = 4",
            },
            {
                "step_number": 4,
                "observation": "Online fulfilment capacity currently at 78%",
                "logic": "4 additional staff per store can handle the projected 62% online surge",
                "data_point": "post_reallocation_capacity = 96%",
            },
        ],
        expected_impact={
            "revenue_impact": "+Rs.2,85,000 from captured online demand across 3 stores",
            "cost_impact": "Rs.12,000 overtime/incentive differential",
            "risk_level": "low",
            "confidence": 0.84,
        },
        prepared_execution={
            "reallocation_per_store": {
                "from_role": "floor_sales",
                "to_role": "online_fulfillment",
                "headcount": 4,
            },
            "duration_days": 3,
            "affected_stores_count": 3,
            "start_date": (_now() + timedelta(days=1)).strftime("%Y-%m-%d"),
            "shift_pattern": "split_shift_with_online_priority",
            "overtime_budget_per_store": 4000,
        },
        category="Operations",
        affected_stores=["Mumbai - Andheri", "Mumbai - Bandra", "Mumbai - Powai"],
        affected_products=[],
        expires_hours=18,
    )


def _seasonal_demand_purchase_order() -> dict:
    """Seasonal demand spike incoming -> purchase order."""
    return _make_action(
        action_type="purchase_order",
        priority="high",
        title="Seasonal PO: Festive Kurta Collection for Diwali Rush",
        description=(
            "Diwali is 32 days away. Festive ethnic wear sales historically spike "
            "4.5x baseline during the 3-week pre-Diwali window. Current kurta "
            "inventory covers only 11 days at the projected demand rate. A bulk "
            "purchase order of 3,600 units across 6 SKUs is recommended to meet "
            "the anticipated demand surge."
        ),
        reasoning_chain=[
            {
                "step_number": 1,
                "observation": "Diwali falls on the 32nd day from today",
                "logic": "Festive buying typically begins 21 days before Diwali",
                "data_point": "days_to_buying_window = 11",
            },
            {
                "step_number": 2,
                "observation": "Current festive kurta inventory is 1,940 units across 18 stores",
                "logic": "Baseline sell-through is 4.8 units/day/store; festive multiplier is 4.5x",
                "data_point": "projected_demand = 21.6 units/day/store",
            },
            {
                "step_number": 3,
                "observation": "At projected demand, current inventory lasts 5 days into the window",
                "logic": "Shortfall is approximately 3,600 units for the 21-day window",
                "data_point": "inventory_gap = 3,600 units",
            },
            {
                "step_number": 4,
                "observation": "Supplier can deliver in 10 days with standard shipping",
                "logic": "Order must be placed within 24 hours to arrive before window opens",
                "data_point": "order_deadline = tomorrow EOD",
            },
            {
                "step_number": 5,
                "observation": "Festive kurtas carry an average margin of 58%",
                "logic": "High-margin category; stockout would mean significant lost revenue",
                "data_point": "revenue_at_risk = Rs.46,80,000",
            },
        ],
        expected_impact={
            "revenue_impact": "+Rs.46,80,000 over 21-day festive window",
            "cost_impact": "Rs.18,72,000 procurement cost (3,600 units x avg Rs.520)",
            "risk_level": "medium",
            "confidence": 0.88,
        },
        prepared_execution={
            "order_lines": [
                {"sku": "FK-501", "name": "Silk Blend Festive Kurta - Navy", "qty": 720, "unit_cost": 540},
                {"sku": "FK-502", "name": "Silk Blend Festive Kurta - Maroon", "qty": 680, "unit_cost": 540},
                {"sku": "FK-503", "name": "Embroidered Cotton Kurta - White", "qty": 600, "unit_cost": 480},
                {"sku": "FK-504", "name": "Embroidered Cotton Kurta - Beige", "qty": 580, "unit_cost": 480},
                {"sku": "FK-505", "name": "Jacquard Festive Kurta - Gold", "qty": 520, "unit_cost": 560},
                {"sku": "FK-506", "name": "Jacquard Festive Kurta - Teal", "qty": 500, "unit_cost": 560},
            ],
            "total_units": 3600,
            "total_order_value": "Rs.18,72,000",
            "supplier": "Lucknow Heritage Weaves Pvt Ltd",
            "shipping_mode": "standard_road",
            "expected_delivery_date": (_now() + timedelta(days=10)).strftime("%Y-%m-%d"),
        },
        category="Ethnic Wear",
        affected_stores=[
            "Mumbai - Andheri", "Mumbai - Bandra", "Delhi - Connaught Place",
            "Delhi - Saket", "Bengaluru - Indiranagar", "Bengaluru - Koramangala",
            "Hyderabad - Jubilee Hills", "Chennai - T Nagar", "Pune - Koregaon Park",
            "Kolkata - Park Street", "Ahmedabad - SG Highway", "Jaipur - MI Road",
            "Lucknow - Hazratganj", "Chandigarh - Sector 17", "Kochi - MG Road",
            "Indore - Vijay Nagar", "Nagpur - Dharampeth", "Patna - Boring Road",
        ],
        affected_products=[
            "Silk Blend Festive Kurta - Navy (FK-501)",
            "Silk Blend Festive Kurta - Maroon (FK-502)",
            "Embroidered Cotton Kurta - White (FK-503)",
            "Embroidered Cotton Kurta - Beige (FK-504)",
            "Jacquard Festive Kurta - Gold (FK-505)",
            "Jacquard Festive Kurta - Teal (FK-506)",
        ],
        expires_hours=24,
    )


def _dead_inventory_markdown() -> dict:
    """Dead inventory warning -> markdown proposal."""
    return _make_action(
        action_type="promotion_draft",
        priority="medium",
        title="Dead Stock Markdown: Winter Puffer Jackets End-of-Life Clearance",
        description=(
            "Winter Puffer Jackets (SKU PJ-7781, PJ-7782) have sold only 23 units "
            "in the last 45 days across all stores. With 640 units remaining and "
            "summer collections occupying shelf space, a deep markdown of 50% is "
            "recommended to liquidate before the write-off threshold."
        ),
        reasoning_chain=[
            {
                "step_number": 1,
                "observation": "640 puffer jackets remain in inventory across 10 stores",
                "logic": "Only 23 units sold in the past 45 days — sell-through rate is 0.05 units/day/store",
                "data_point": "days_to_clear_at_current_rate = 1,280",
            },
            {
                "step_number": 2,
                "observation": "Company write-off policy triggers at 180 days of stagnant inventory",
                "logic": "Already at day 135; only 45 days remain before full write-off",
                "data_point": "days_to_write_off = 45",
            },
            {
                "step_number": 3,
                "observation": "Original price Rs.3,499; cost Rs.1,400 per unit",
                "logic": "At 50% markdown (Rs.1,750), we still recover Rs.350 above cost per unit",
                "data_point": "recovery_per_unit = Rs.350",
            },
            {
                "step_number": 4,
                "observation": "Historical deep-markdown lift for outerwear is 8.2x baseline",
                "logic": "At 8.2x, projected to sell ~260 units in 14-day campaign",
                "data_point": "projected_clearance = 260 units (40.6% of stock)",
            },
        ],
        expected_impact={
            "revenue_impact": "Rs.4,55,000 recovered vs Rs.0 at write-off",
            "cost_impact": "Rs.8,500 markdown signage and app push notifications",
            "risk_level": "low",
            "confidence": 0.79,
        },
        prepared_execution={
            "target_skus": ["PJ-7781", "PJ-7782"],
            "original_price": 3499,
            "markdown_price": 1750,
            "discount_percent": 50,
            "campaign_duration_days": 14,
            "channels": ["in_store", "website", "app"],
            "additional_actions": [
                "Feature on homepage clearance banner",
                "Send push notification to bargain_hunters segment",
                "Cross-list on marketplace partners (Myntra, Ajio)",
            ],
        },
        category="Outerwear",
        affected_stores=[
            "Delhi - Connaught Place", "Delhi - Saket", "Chandigarh - Sector 17",
            "Lucknow - Hazratganj", "Jaipur - MI Road", "Kolkata - Park Street",
            "Pune - Koregaon Park", "Ahmedabad - SG Highway",
            "Bengaluru - Indiranagar", "Mumbai - Andheri",
        ],
        affected_products=[
            "Winter Puffer Jacket - Black (PJ-7781)",
            "Winter Puffer Jacket - Olive (PJ-7782)",
        ],
        expires_hours=72,
    )


def _high_churn_loyalty_promotion() -> dict:
    """High churn segment detected -> loyalty promotion."""
    return _make_action(
        action_type="promotion_draft",
        priority="high",
        title="Churn Rescue: Targeted Win-Back for Lapsed Premium Customers",
        description=(
            "The customer intelligence model flags 2,340 Premium-tier customers "
            "with churn probability > 0.72. This segment historically contributed "
            "Rs.18,200 average annual spend. A personalised win-back campaign with "
            "tiered incentives is proposed to re-engage before they defect."
        ),
        reasoning_chain=[
            {
                "step_number": 1,
                "observation": "2,340 Premium customers have churn probability above 0.72",
                "logic": "Average days since last purchase for this cohort is 87 days (vs 28-day norm)",
                "data_point": "avg_days_since_last_purchase = 87",
            },
            {
                "step_number": 2,
                "observation": "This segment's average annual spend is Rs.18,200",
                "logic": "Total revenue at risk is Rs.4.26 crore annually",
                "data_point": "revenue_at_risk = Rs.4,25,88,000",
            },
            {
                "step_number": 3,
                "observation": "Previous win-back campaigns recovered 22% of lapsed customers",
                "logic": "Tiered incentives (Rs.300/Rs.500/Rs.750 vouchers) can push recovery to ~28%",
                "data_point": "projected_recovery_rate = 28%",
            },
            {
                "step_number": 4,
                "observation": "Cost of new customer acquisition is Rs.1,450",
                "logic": "Win-back at avg Rs.500 voucher is 65% cheaper than acquiring replacement",
                "data_point": "cost_saving_vs_acquisition = 65%",
            },
        ],
        expected_impact={
            "revenue_impact": "+Rs.1,19,24,000 annual recovered revenue (28% of at-risk base)",
            "cost_impact": "Rs.11,70,000 in voucher redemptions (estimated 50% redemption rate)",
            "risk_level": "low",
            "confidence": 0.74,
        },
        prepared_execution={
            "campaign_type": "personalised_win_back",
            "target_segment": "premium_high_churn",
            "audience_size": 2340,
            "incentive_tiers": [
                {"days_lapsed": "60-90", "voucher_value": 300, "message_tone": "we_miss_you"},
                {"days_lapsed": "90-120", "voucher_value": 500, "message_tone": "exclusive_comeback"},
                {"days_lapsed": "120+", "voucher_value": 750, "message_tone": "vip_last_chance"},
            ],
            "channels": ["email", "sms", "app_push", "whatsapp"],
            "duration_days": 14,
            "start_date": (_now() + timedelta(days=2)).strftime("%Y-%m-%d"),
        },
        category="Customer Retention",
        affected_stores=[
            "Mumbai - Andheri", "Mumbai - Bandra", "Delhi - Connaught Place",
            "Delhi - Saket", "Bengaluru - Indiranagar", "Bengaluru - Koramangala",
            "Hyderabad - Jubilee Hills", "Chennai - T Nagar",
        ],
        affected_products=[],
        expires_hours=48,
    )


def _demand_anomaly_investigation() -> dict:
    """Demand anomaly detected -> investigation alert."""
    return _make_action(
        action_type="store_alert",
        priority="medium",
        title="Demand Anomaly: Unusual Spike in Denim Sales at Bengaluru Stores",
        description=(
            "Bengaluru Indiranagar and Koramangala stores reported a 340% spike "
            "in denim jeans sales over the last 72 hours with no active promotion "
            "or known event. This is a 4.2-sigma deviation from the baseline. "
            "Investigation is recommended to determine if this is organic demand, "
            "a data pipeline anomaly, or an external driver (competitor closure, "
            "social-media trend, college fest season)."
        ),
        reasoning_chain=[
            {
                "step_number": 1,
                "observation": "Denim jeans sales at 2 Bengaluru stores spiked 340% in 72 hours",
                "logic": "Baseline for these stores is 8.4 units/day combined; actual was 37 units/day",
                "data_point": "deviation = 4.2 sigma",
            },
            {
                "step_number": 2,
                "observation": "No active promotions or markdowns running on denim category",
                "logic": "Spike is not promotion-driven; must be an external or organic factor",
                "data_point": "active_denim_promotions = 0",
            },
            {
                "step_number": 3,
                "observation": "Social listening picks up trending denim content from Bengaluru influencers",
                "logic": "Possible viral trend driving footfall; if sustained, inventory will deplete in 6 days",
                "data_point": "inventory_at_risk_stores = 222 units (6.0 days at current rate)",
            },
            {
                "step_number": 4,
                "observation": "Nearby competitor (TrendVogue) Koramangala branch closed for renovation",
                "logic": "Displaced customers may be visiting our store temporarily",
                "data_point": "competitor_closure_confirmed = True",
            },
        ],
        expected_impact={
            "revenue_impact": "Rs.1,85,000 incremental if trend sustained for 7 more days",
            "cost_impact": "Rs.0 (investigation only)",
            "risk_level": "medium",
            "confidence": 0.68,
        },
        prepared_execution={
            "investigation_tasks": [
                "Verify POS data integrity for Bengaluru stores",
                "Confirm competitor closure timeline with field team",
                "Monitor social media denim trend for Bengaluru geo-tag",
                "Prepare contingency replenishment if trend holds for 48 more hours",
            ],
            "escalation_threshold": "If spike persists > 48 hours, trigger auto-replenishment",
            "assigned_team": "Regional Manager - South",
        },
        category="Denim",
        affected_stores=["Bengaluru - Indiranagar", "Bengaluru - Koramangala"],
        affected_products=[
            "Slim Fit Denim Jeans - Blue (DJ-4401)",
            "Slim Fit Denim Jeans - Black (DJ-4402)",
            "Relaxed Fit Denim Jeans - Indigo (DJ-4410)",
        ],
        expires_hours=24,
    )


def _weekend_footfall_staff_boost() -> dict:
    """Predicted high footfall weekend -> proactive staff boost."""
    return _make_action(
        action_type="staff_allocation",
        priority="low",
        title="Weekend Staff Boost: High Footfall Predicted for Delhi Stores",
        description=(
            "The footfall prediction model projects 28% above-average weekend "
            "traffic at Delhi stores due to a combination of end-of-month salary "
            "cycle and a nearby exhibition at Pragati Maidan. Adding 2 temporary "
            "staff per store from the flex pool is recommended."
        ),
        reasoning_chain=[
            {
                "step_number": 1,
                "observation": "Footfall model projects 28% above-average traffic this weekend at Delhi",
                "logic": "Converging factors: end-of-month salary cycle + Pragati Maidan exhibition",
                "data_point": "predicted_footfall_lift = 28%",
            },
            {
                "step_number": 2,
                "observation": "Current staff-to-customer ratio at Delhi stores is 1:18",
                "logic": "Optimal ratio is 1:14; with 28% more footfall, ratio degrades to 1:23",
                "data_point": "projected_ratio_without_action = 1:23",
            },
            {
                "step_number": 3,
                "observation": "Flex pool has 8 available trained staff in Delhi NCR",
                "logic": "Deploying 2 per store across 4 stores restores ratio to 1:16",
                "data_point": "post_action_ratio = 1:16",
            },
        ],
        expected_impact={
            "revenue_impact": "+Rs.1,40,000 from improved conversion (est. 3% lift)",
            "cost_impact": "Rs.24,000 temporary staff wages (2 days x 4 stores x Rs.3,000/day)",
            "risk_level": "low",
            "confidence": 0.72,
        },
        prepared_execution={
            "additional_staff_per_store": 2,
            "flex_pool_deployment": True,
            "duration": "Saturday-Sunday",
            "stores": [
                "Delhi - Connaught Place", "Delhi - Saket",
                "Delhi - Rajouri Garden", "Delhi - Lajpat Nagar",
            ],
            "total_additional_headcount": 8,
            "cost_per_person_per_day": 3000,
        },
        category="Operations",
        affected_stores=[
            "Delhi - Connaught Place", "Delhi - Saket",
            "Delhi - Rajouri Garden", "Delhi - Lajpat Nagar",
        ],
        affected_products=[],
        expires_hours=36,
    )


def _monsoon_rainwear_purchase_order() -> dict:
    """Monsoon forecast -> rainwear purchase order."""
    return _make_action(
        action_type="purchase_order",
        priority="medium",
        title="Pre-Monsoon PO: Rainwear and Waterproof Accessories Stocking",
        description=(
            "IMD long-range forecast confirms above-normal monsoon expected in 25 "
            "days. Current rainwear inventory is at 18% of last monsoon's peak "
            "stock level. A proactive purchase order for umbrellas, rain jackets, "
            "and waterproof footwear is recommended to capture early-monsoon demand."
        ),
        reasoning_chain=[
            {
                "step_number": 1,
                "observation": "IMD predicts above-normal monsoon onset in 25 days for western India",
                "logic": "Historically, rainwear sales begin 10 days before monsoon onset",
                "data_point": "days_to_demand_start = 15",
            },
            {
                "step_number": 2,
                "observation": "Current rainwear inventory: 380 units (18% of last year's peak stock)",
                "logic": "Last monsoon peak required 2,100 units; current stock is critically low",
                "data_point": "stock_coverage_vs_required = 18%",
            },
            {
                "step_number": 3,
                "observation": "Rainwear supplier lead time is 12 days",
                "logic": "Order must be placed within 3 days to arrive before demand window",
                "data_point": "order_window_remaining = 3 days",
            },
            {
                "step_number": 4,
                "observation": "Rainwear category margin is 62% — highest in accessories",
                "logic": "Early stocking captures full-price demand before competitors react",
                "data_point": "category_margin = 62%",
            },
        ],
        expected_impact={
            "revenue_impact": "+Rs.8,40,000 over 45-day monsoon window",
            "cost_impact": "Rs.3,15,000 procurement cost",
            "risk_level": "low",
            "confidence": 0.81,
        },
        prepared_execution={
            "order_lines": [
                {"sku": "RW-101", "name": "Compact Folding Umbrella", "qty": 600, "unit_cost": 120},
                {"sku": "RW-102", "name": "Lightweight Rain Jacket - Unisex", "qty": 450, "unit_cost": 380},
                {"sku": "RW-103", "name": "Waterproof Tote Bag", "qty": 350, "unit_cost": 210},
                {"sku": "RW-104", "name": "Waterproof Shoe Covers", "qty": 500, "unit_cost": 90},
            ],
            "total_units": 1900,
            "total_order_value": "Rs.3,15,500",
            "supplier": "RainGuard Industries",
            "shipping_mode": "standard_road",
            "expected_delivery_date": (_now() + timedelta(days=12)).strftime("%Y-%m-%d"),
        },
        category="Rainwear & Accessories",
        affected_stores=[
            "Mumbai - Andheri", "Mumbai - Bandra", "Mumbai - Powai",
            "Pune - Koregaon Park", "Goa - Panaji", "Kochi - MG Road",
            "Mangalore - Hampankatta", "Bengaluru - Indiranagar",
        ],
        affected_products=[
            "Compact Folding Umbrella (RW-101)",
            "Lightweight Rain Jacket - Unisex (RW-102)",
            "Waterproof Tote Bag (RW-103)",
            "Waterproof Shoe Covers (RW-104)",
        ],
        expires_hours=72,
    )


def _expiring_stock_store_alert() -> dict:
    """Perishable / date-sensitive stock nearing expiry -> store alert."""
    return _make_action(
        action_type="store_alert",
        priority="critical",
        title="Expiry Alert: Fragrance Samples Batch Nearing Shelf-Life Limit",
        description=(
            "1,200 fragrance tester units (Batch FR-B0892) across 8 stores have "
            "only 15 days of shelf life remaining. Company policy mandates removal "
            "7 days before expiry. Store teams must execute a rapid sell-through "
            "via bundle offers or initiate return-to-vendor within 48 hours."
        ),
        reasoning_chain=[
            {
                "step_number": 1,
                "observation": "Batch FR-B0892 fragrance testers have 15 days of shelf life remaining",
                "logic": "Policy requires removal 7 days before expiry — effective window is 8 days",
                "data_point": "actionable_window = 8 days",
            },
            {
                "step_number": 2,
                "observation": "1,200 units across 8 stores at avg cost of Rs.180/unit",
                "logic": "Total inventory value at risk is Rs.2,16,000",
                "data_point": "value_at_risk = Rs.2,16,000",
            },
            {
                "step_number": 3,
                "observation": "Return-to-vendor clause covers 60% of cost for stock within 10 days of expiry",
                "logic": "Returning now yields Rs.1,29,600 recovery; waiting yields Rs.0",
                "data_point": "vendor_recovery_value = Rs.1,29,600",
            },
            {
                "step_number": 4,
                "observation": "Alternative: bundle with full-size fragrance at Rs.100 off",
                "logic": "Could move ~400 units at Rs.280 each, recovering Rs.1,12,000",
                "data_point": "bundle_recovery_estimate = Rs.1,12,000",
            },
        ],
        expected_impact={
            "revenue_impact": "Rs.1,29,600 recovered via vendor return (preferred) or Rs.1,12,000 via bundle",
            "cost_impact": "Rs.4,800 logistics for return-to-vendor",
            "risk_level": "high",
            "confidence": 0.92,
        },
        prepared_execution={
            "primary_action": "return_to_vendor",
            "fallback_action": "bundle_promotion",
            "batch_id": "FR-B0892",
            "total_units": 1200,
            "vendor_return_deadline": (_now() + timedelta(days=2)).strftime("%Y-%m-%d"),
            "bundle_offer": {
                "bundle_discount": 100,
                "pair_with": "Full-size fragrance (any SKU)",
                "duration_days": 5,
            },
            "store_instructions": "Pull testers from shelf display and stage for return pickup",
        },
        category="Fragrances",
        affected_stores=[
            "Mumbai - Andheri", "Delhi - Connaught Place", "Bengaluru - Indiranagar",
            "Hyderabad - Jubilee Hills", "Chennai - T Nagar", "Pune - Koregaon Park",
            "Kolkata - Park Street", "Ahmedabad - SG Highway",
        ],
        affected_products=["Fragrance Tester Assortment (FR-B0892)"],
        expires_hours=48,
    )


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def generate_action_cards() -> list[dict]:
    """Generate a full set of realistic action cards from simulated retail
    scenarios and store them in the module-level action store.

    Returns the list of generated action cards (8-12 cards).
    """
    global _initialized

    # Avoid regenerating on repeated calls; return cached set
    if _initialized and _action_store:
        return list(_action_store)

    generators = [
        _slow_moving_inventory_promotion,
        _stockout_risk_replenishment,
        _competitor_price_undercut,
        _weather_impact_staff_reallocation,
        _seasonal_demand_purchase_order,
        _dead_inventory_markdown,
        _high_churn_loyalty_promotion,
        _demand_anomaly_investigation,
        _weekend_footfall_staff_boost,
        _monsoon_rainwear_purchase_order,
        _expiring_stock_store_alert,
    ]

    _action_store.clear()
    for gen in generators:
        _action_store.append(gen())

    _initialized = True
    return list(_action_store)


_last_spawn_check: float = 0


def _maybe_spawn_new_action():
    """Periodically spawn a new action card from live events.
    Checks every ~90 seconds, generates 0-1 new pending card."""
    import time as _time
    global _last_spawn_check
    now = _time.time()
    if now - _last_spawn_check < 90:
        return
    _last_spawn_check = now

    # Only spawn if there are fewer than 15 pending
    pending = sum(1 for a in _action_store if a["status"] == "pending")
    if pending >= 15:
        return

    rng = random.Random(int(now // 90))
    if rng.random() < 0.4:
        return  # 60% chance to spawn

    # Pick a random generator and create a new card
    generators = [
        _slow_moving_inventory_promotion,
        _stockout_risk_replenishment,
        _competitor_price_undercut,
        _weather_impact_staff_reallocation,
        _demand_anomaly_investigation,
    ]
    gen = rng.choice(generators)
    new_card = gen()
    # Give it a unique ID so it doesn't clash
    new_card["id"] = f"ACT-{uuid4().hex[:8].upper()}"
    new_card["created_at"] = _now().isoformat()
    new_card["title"] = "[NEW] " + new_card["title"]
    _action_store.append(new_card)


def get_action_cards() -> list[dict]:
    """Return all action cards. Generates them if not yet initialised.
    Also spawns new cards periodically."""
    if not _initialized:
        generate_action_cards()
    _maybe_spawn_new_action()
    return list(_action_store)


def get_action_by_id(action_id: str) -> dict | None:
    """Look up a single action card by its id."""
    for action in _action_store:
        if action["id"] == action_id:
            return dict(action)
    return None


def approve_action(action_id: str) -> dict | None:
    """Approve a pending action card. Returns the updated card or None if not
    found. Only pending actions can be approved."""
    for action in _action_store:
        if action["id"] == action_id:
            if action["status"] != "pending":
                return {
                    "error": f"Cannot approve action in '{action['status']}' state. "
                             f"Only 'pending' actions can be approved.",
                    "action": dict(action),
                }
            action["status"] = "approved"
            action["approved_at"] = _now().isoformat()
            return dict(action)
    return None


def reject_action(action_id: str, reason: str = "") -> dict | None:
    """Reject a pending action card with an optional reason. Returns the
    updated card or None if not found. Only pending actions can be rejected."""
    for action in _action_store:
        if action["id"] == action_id:
            if action["status"] != "pending":
                return {
                    "error": f"Cannot reject action in '{action['status']}' state. "
                             f"Only 'pending' actions can be rejected.",
                    "action": dict(action),
                }
            action["status"] = "rejected"
            action["rejected_at"] = _now().isoformat()
            action["rejection_reason"] = reason
            return dict(action)
    return None


def get_action_summary() -> dict:
    """Return aggregate counts of actions grouped by type, priority, and
    status.  Useful for dashboard widgets."""
    if not _initialized:
        generate_action_cards()

    summary: dict = {
        "total": len(_action_store),
        "by_type": {},
        "by_priority": {},
        "by_status": {},
    }

    for action in _action_store:
        # By type
        atype = action["type"]
        summary["by_type"][atype] = summary["by_type"].get(atype, 0) + 1

        # By priority
        prio = action["priority"]
        summary["by_priority"][prio] = summary["by_priority"].get(prio, 0) + 1

        # By status
        status = action["status"]
        summary["by_status"][status] = summary["by_status"].get(status, 0) + 1

    return summary


def reset_action_store() -> None:
    """Clear all actions and reset the initialised flag.  Useful for testing
    or forcing a fresh generation cycle."""
    global _initialized
    _action_store.clear()
    _initialized = False

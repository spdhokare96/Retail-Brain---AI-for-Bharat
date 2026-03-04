"""Retailer DNA / Onboarding Service.

Manages retailer profile data through a conversational onboarding flow.
Profile data personalizes AI recommendations across the platform.
Uses module-level storage to simulate a database.
"""

import random
from datetime import datetime, timedelta
from functools import lru_cache

# ── Seed for reproducibility ─────────────────────────────────
random.seed(42)

# ── Module-level profile storage (simulating DB) ─────────────

_RETAILER_PROFILES: dict[str, dict] = {}

# Default demo profile for "Ravi" running fashion stores in Pune
_DEFAULT_PROFILE = {
    "retailer_id": "RAVI-001",
    "name": "Ravi Kulkarni",
    "business_name": "FreshMart Retail Pvt. Ltd.",
    "email": "ravi.kulkarni@freshmart.in",
    "phone": "+91-98765-43210",
    "city": "Pune",
    "state": "Maharashtra",
    "business_type": "multi_store_retail",
    "store_count": 50,
    "primary_cities": ["Pune", "Mumbai", "Delhi", "Bangalore", "Hyderabad"],
    "strongest_category": "Clothing",
    "categories_sold": ["Clothing", "Groceries", "Electronics", "Beauty", "Home"],
    "avg_monthly_revenue_inr": 85000000,
    "avg_ticket_size_inr": 1450,
    "customer_base_size": 125000,
    "years_in_business": 12,
    "business_challenges": [
        "inventory_optimization",
        "customer_retention",
        "pricing_competition",
    ],
    "growth_goals": [
        "expand_to_tier2_cities",
        "increase_online_presence",
        "improve_margins",
    ],
    "seasonal_risks": [
        "monsoon_footfall_drop",
        "post_diwali_slump",
        "summer_clothing_overstock",
    ],
    "tech_maturity": "intermediate",
    "current_tools": ["POS_system", "basic_ERP", "WhatsApp_marketing"],
    "pain_points": [
        "Manual inventory counting wastes 40+ hours per month",
        "Competitor pricing changes not detected quickly enough",
        "Customer churn not identified until too late",
        "Promotion ROI hard to measure",
    ],
    "onboarding_completed": True,
    "onboarding_completed_at": "2026-02-15T10:30:00Z",
    "profile_completeness_pct": 100,
    "created_at": "2026-02-15T10:00:00Z",
    "updated_at": "2026-03-01T14:00:00Z",
}

# Seed the default profile
_RETAILER_PROFILES["RAVI-001"] = _DEFAULT_PROFILE.copy()


# ── Onboarding question flow ─────────────────────────────────

_ONBOARDING_QUESTIONS = [
    {
        "question_id": "q1_business_name",
        "step": 1,
        "question": "What is your business name?",
        "type": "text",
        "placeholder": "e.g., FreshMart Retail Pvt. Ltd.",
        "required": True,
        "help_text": "Your registered business name as it appears on invoices.",
    },
    {
        "question_id": "q2_store_count",
        "step": 2,
        "question": "How many stores do you currently operate?",
        "type": "number",
        "placeholder": "e.g., 15",
        "required": True,
        "help_text": "Include all formats — hypermarkets, supermarkets, and express stores.",
    },
    {
        "question_id": "q3_primary_cities",
        "step": 3,
        "question": "Which cities are your stores in?",
        "type": "multi_select",
        "options": [
            "Mumbai", "Delhi", "Pune", "Bangalore", "Hyderabad", "Chennai",
            "Kolkata", "Ahmedabad", "Jaipur", "Lucknow", "Kochi", "Chandigarh",
            "Indore", "Nagpur", "Surat", "Noida", "Gurgaon", "Other",
        ],
        "required": True,
        "help_text": "Select all cities where you have at least one store.",
    },
    {
        "question_id": "q4_strongest_category",
        "step": 4,
        "question": "What is your strongest product category?",
        "type": "single_select",
        "options": ["Clothing", "Groceries", "Electronics", "Beauty", "Home", "Footwear", "Accessories"],
        "required": True,
        "help_text": "The category that drives the most revenue or has the best margins.",
    },
    {
        "question_id": "q5_categories_sold",
        "step": 5,
        "question": "Which product categories do you sell?",
        "type": "multi_select",
        "options": [
            "Clothing", "Groceries", "Electronics", "Beauty", "Home",
            "Footwear", "Accessories", "Sports", "Toys", "Stationery",
        ],
        "required": True,
        "help_text": "Select all categories available in your stores.",
    },
    {
        "question_id": "q6_avg_revenue",
        "step": 6,
        "question": "What is your approximate monthly revenue (all stores combined)?",
        "type": "single_select",
        "options": [
            "Below INR 10 lakh",
            "INR 10 lakh - 50 lakh",
            "INR 50 lakh - 2 crore",
            "INR 2 crore - 10 crore",
            "Above INR 10 crore",
        ],
        "required": True,
        "help_text": "Approximate total monthly revenue helps us calibrate recommendations.",
    },
    {
        "question_id": "q7_business_challenges",
        "step": 7,
        "question": "What are your top business challenges? (select up to 3)",
        "type": "multi_select",
        "max_selections": 3,
        "options": [
            "Inventory Optimization",
            "Customer Retention / Churn",
            "Pricing & Competition",
            "Demand Forecasting",
            "Staff Management",
            "Supply Chain Delays",
            "Promotion Effectiveness",
            "Store Expansion Planning",
            "Digital Transformation",
            "Margin Improvement",
        ],
        "required": True,
        "help_text": "We will prioritize AI insights based on your biggest pain points.",
    },
    {
        "question_id": "q8_growth_goals",
        "step": 8,
        "question": "What are your growth goals for the next 12 months?",
        "type": "multi_select",
        "max_selections": 3,
        "options": [
            "Expand to New Cities",
            "Increase Same-Store Revenue",
            "Improve Profit Margins",
            "Launch Online / Omnichannel",
            "Build Customer Loyalty Program",
            "Reduce Operational Costs",
            "Enter New Product Categories",
            "Franchise Model Expansion",
        ],
        "required": True,
        "help_text": "Your goals shape the AI recommendations dashboard.",
    },
    {
        "question_id": "q9_seasonal_risks",
        "step": 9,
        "question": "What seasonal risks affect your business most?",
        "type": "multi_select",
        "options": [
            "Monsoon Footfall Drop (Jul-Sep)",
            "Post-Diwali Sales Slump (Nov-Dec)",
            "Summer Heat Impact (Apr-Jun)",
            "Year-End Inventory Clearance (Mar)",
            "Wedding Season Demand Spikes (Oct-Feb)",
            "Back-to-School Rush (Jun-Jul)",
            "Festival Season Overstock Risk",
            "Republic/Independence Day Sale Pressure",
        ],
        "required": False,
        "help_text": "Helps our AI prepare seasonal forecasts and inventory alerts.",
    },
    {
        "question_id": "q10_tech_maturity",
        "step": 10,
        "question": "How would you describe your current technology setup?",
        "type": "single_select",
        "options": [
            "Basic — Paper/spreadsheet based",
            "Beginner — POS system only",
            "Intermediate — POS + basic ERP",
            "Advanced — ERP + CRM + analytics",
            "Cutting Edge — Cloud + AI + automation",
        ],
        "required": True,
        "help_text": "We adjust the platform complexity based on your team's tech comfort level.",
    },
]


# ── Public API ────────────────────────────────────────────────

@lru_cache(maxsize=1)
def get_onboarding_questions() -> list[dict]:
    """Return the onboarding question flow for new retailers."""
    return _ONBOARDING_QUESTIONS


def save_profile(answers: dict) -> dict:
    """Save or update retailer profile from onboarding answers.

    Args:
        answers: Dict mapping question_id to answer values.
            Example: {"q1_business_name": "MyStore", "q2_store_count": 10, ...}

    Returns:
        Saved profile dict with confirmation.
    """
    retailer_id = answers.get("retailer_id", f"RET-{random.randint(1000, 9999)}")

    # Map answers to profile fields
    revenue_mapping = {
        "Below INR 10 lakh": 500000,
        "INR 10 lakh - 50 lakh": 3000000,
        "INR 50 lakh - 2 crore": 12500000,
        "INR 2 crore - 10 crore": 60000000,
        "Above INR 10 crore": 150000000,
    }

    tech_mapping = {
        "Basic — Paper/spreadsheet based": "basic",
        "Beginner — POS system only": "beginner",
        "Intermediate — POS + basic ERP": "intermediate",
        "Advanced — ERP + CRM + analytics": "advanced",
        "Cutting Edge — Cloud + AI + automation": "cutting_edge",
    }

    profile = {
        "retailer_id": retailer_id,
        "name": answers.get("name", ""),
        "business_name": answers.get("q1_business_name", ""),
        "email": answers.get("email", ""),
        "phone": answers.get("phone", ""),
        "city": (answers.get("q3_primary_cities", [""])[0]
                 if isinstance(answers.get("q3_primary_cities"), list)
                 else answers.get("q3_primary_cities", "")),
        "state": "",
        "business_type": "retail",
        "store_count": int(answers.get("q2_store_count", 1)),
        "primary_cities": answers.get("q3_primary_cities", []),
        "strongest_category": answers.get("q4_strongest_category", ""),
        "categories_sold": answers.get("q5_categories_sold", []),
        "avg_monthly_revenue_inr": revenue_mapping.get(
            answers.get("q6_avg_revenue", ""), 0
        ),
        "business_challenges": answers.get("q7_business_challenges", []),
        "growth_goals": answers.get("q8_growth_goals", []),
        "seasonal_risks": answers.get("q9_seasonal_risks", []),
        "tech_maturity": tech_mapping.get(answers.get("q10_tech_maturity", ""), "basic"),
        "onboarding_completed": True,
        "onboarding_completed_at": datetime(2026, 3, 3).isoformat() + "Z",
        "profile_completeness_pct": _calculate_completeness(answers),
        "created_at": datetime(2026, 3, 3).isoformat() + "Z",
        "updated_at": datetime(2026, 3, 3).isoformat() + "Z",
    }

    _RETAILER_PROFILES[retailer_id] = profile

    return {
        "status": "saved",
        "retailer_id": retailer_id,
        "profile_completeness_pct": profile["profile_completeness_pct"],
        "message": (
            f"Profile saved successfully for {profile['business_name']}. "
            f"AI recommendations will now be personalized based on your profile."
        ),
        "profile": profile,
    }


def _calculate_completeness(answers: dict) -> int:
    """Calculate profile completeness percentage based on answered questions."""
    required_fields = [
        "q1_business_name", "q2_store_count", "q3_primary_cities",
        "q4_strongest_category", "q5_categories_sold", "q6_avg_revenue",
        "q7_business_challenges", "q8_growth_goals", "q10_tech_maturity",
    ]
    answered = sum(1 for f in required_fields if answers.get(f))
    return round(answered / len(required_fields) * 100)


def get_retailer_profile(retailer_id: str = "RAVI-001") -> dict:
    """Retrieve a retailer's profile.

    Args:
        retailer_id: Retailer identifier. Defaults to demo profile "RAVI-001".

    Returns:
        Retailer profile dict, or error dict if not found.
    """
    profile = _RETAILER_PROFILES.get(retailer_id)
    if not profile:
        return {
            "status": "not_found",
            "retailer_id": retailer_id,
            "message": "Retailer profile not found. Please complete onboarding first.",
            "onboarding_url": "/onboarding",
        }
    return {
        "status": "found",
        "profile": profile,
    }


def get_personalized_insights(retailer_id: str = "RAVI-001") -> dict:
    """Generate personalized AI insights based on retailer profile.

    Args:
        retailer_id: Retailer identifier. Defaults to demo profile "RAVI-001".

    Returns:
        Dict with personalized recommendations, priority modules, and action items.
    """
    profile_result = get_retailer_profile(retailer_id)
    if profile_result["status"] == "not_found":
        return profile_result

    profile = profile_result["profile"]
    rng = random.Random(hash(retailer_id))

    # Generate insights based on profile
    insights = {
        "retailer_id": retailer_id,
        "business_name": profile.get("business_name", ""),
        "generated_at": datetime(2026, 3, 3).isoformat() + "Z",
    }

    # Priority modules based on challenges
    challenge_to_module = {
        "inventory_optimization": {
            "module": "Smart Inventory",
            "priority": "critical",
            "insight": (
                f"With {profile.get('store_count', 0)} stores, inventory misalignment "
                f"could be costing you INR {rng.randint(5, 25)} lakh/month. "
                f"AI-driven demand forecasting can reduce overstock by 23%."
            ),
            "action": "Enable demand-based auto-replenishment for top 20 SKUs",
        },
        "Inventory Optimization": {
            "module": "Smart Inventory",
            "priority": "critical",
            "insight": (
                f"With {profile.get('store_count', 0)} stores, inventory misalignment "
                f"could be costing you INR {rng.randint(5, 25)} lakh/month. "
                f"AI-driven demand forecasting can reduce overstock by 23%."
            ),
            "action": "Enable demand-based auto-replenishment for top 20 SKUs",
        },
        "customer_retention": {
            "module": "Customer Intelligence",
            "priority": "high",
            "insight": (
                f"Your customer base of {profile.get('customer_base_size', 0):,} has an estimated "
                f"15% at risk of churn. Personalized engagement could recover "
                f"INR {rng.randint(10, 40)} lakh in annual revenue."
            ),
            "action": "Set up automated churn prediction alerts and win-back campaigns",
        },
        "Customer Retention / Churn": {
            "module": "Customer Intelligence",
            "priority": "high",
            "insight": (
                f"Your customer base of {profile.get('customer_base_size', 0):,} has an estimated "
                f"15% at risk of churn. Personalized engagement could recover "
                f"INR {rng.randint(10, 40)} lakh in annual revenue."
            ),
            "action": "Set up automated churn prediction alerts and win-back campaigns",
        },
        "pricing_competition": {
            "module": "Competitor Intelligence",
            "priority": "high",
            "insight": (
                f"In {', '.join(profile.get('primary_cities', [])[:3])}, competitor price "
                f"tracking shows you are 3-8% higher on {profile.get('strongest_category', 'key')} "
                f"items. Dynamic pricing could improve margins by 4%."
            ),
            "action": "Activate real-time competitor price monitoring",
        },
        "Pricing & Competition": {
            "module": "Competitor Intelligence",
            "priority": "high",
            "insight": (
                f"In {', '.join(profile.get('primary_cities', [])[:3])}, competitor price "
                f"tracking shows you are 3-8% higher on {profile.get('strongest_category', 'key')} "
                f"items. Dynamic pricing could improve margins by 4%."
            ),
            "action": "Activate real-time competitor price monitoring",
        },
        "Demand Forecasting": {
            "module": "Demand Forecasting",
            "priority": "critical",
            "insight": (
                f"N-BEATS model can forecast demand 7 days out with 85% accuracy. "
                f"This reduces emergency restocking costs by ~INR {rng.randint(3, 12)} lakh/month."
            ),
            "action": "Enable weekly demand forecast pipeline for all categories",
        },
        "Promotion Effectiveness": {
            "module": "Promotion ROI Analyzer",
            "priority": "medium",
            "insight": (
                f"Historical promotion data suggests 30% of your promotions have ROI below 1.0x. "
                f"AI-optimized targeting could recover INR {rng.randint(2, 8)} lakh/quarter."
            ),
            "action": "Review underperforming promotions and test AI-recommended alternatives",
        },
    }

    priority_modules = []
    for challenge in profile.get("business_challenges", []):
        module = challenge_to_module.get(challenge)
        if module:
            priority_modules.append(module)

    # If no challenges matched, provide defaults
    if not priority_modules:
        priority_modules = [
            {
                "module": "Dashboard Overview",
                "priority": "medium",
                "insight": "Start with the executive dashboard to get a holistic view of your business.",
                "action": "Explore the KPI dashboard and set up daily email digests",
            },
        ]

    # Seasonal alerts based on profile
    seasonal_alerts = []
    risk_to_alert = {
        "monsoon_footfall_drop": {
            "risk": "Monsoon Impact",
            "months": "July-September",
            "recommendation": (
                f"Based on your {', '.join(profile.get('primary_cities', [])[:2])} stores, "
                f"expect 15-25% footfall decline. Pre-position rain-gear and indoor essentials."
            ),
        },
        "Monsoon Footfall Drop (Jul-Sep)": {
            "risk": "Monsoon Impact",
            "months": "July-September",
            "recommendation": (
                f"Based on your {', '.join(profile.get('primary_cities', [])[:2])} stores, "
                f"expect 15-25% footfall decline. Pre-position rain-gear and indoor essentials."
            ),
        },
        "post_diwali_slump": {
            "risk": "Post-Diwali Slump",
            "months": "November-December",
            "recommendation": (
                "Plan clearance sales for Diwali overstock by late November. "
                "Shift marketing budget to essentials and winter-wear."
            ),
        },
        "Post-Diwali Sales Slump (Nov-Dec)": {
            "risk": "Post-Diwali Slump",
            "months": "November-December",
            "recommendation": (
                "Plan clearance sales for Diwali overstock by late November. "
                "Shift marketing budget to essentials and winter-wear."
            ),
        },
        "summer_clothing_overstock": {
            "risk": "Summer Overstock",
            "months": "April-June",
            "recommendation": (
                f"Your strongest category ({profile.get('strongest_category', 'Clothing')}) "
                f"may face overstock in summer. Reduce procurement by 20% starting March."
            ),
        },
        "Summer Heat Impact (Apr-Jun)": {
            "risk": "Summer Heat Impact",
            "months": "April-June",
            "recommendation": (
                "High temperatures reduce store visits. Increase delivery options "
                "and stock summer essentials (beverages, cotton wear, cooling appliances)."
            ),
        },
    }

    for risk in profile.get("seasonal_risks", []):
        alert = risk_to_alert.get(risk)
        if alert:
            seasonal_alerts.append(alert)

    # Growth recommendations
    growth_recs = []
    goal_to_rec = {
        "expand_to_tier2_cities": (
            "AI site selection model identifies Nashik, Vizag, and Coimbatore as "
            "high-potential Tier-2 cities based on demographic and spending patterns."
        ),
        "Expand to New Cities": (
            "AI site selection model identifies Nashik, Vizag, and Coimbatore as "
            "high-potential Tier-2 cities based on demographic and spending patterns."
        ),
        "increase_online_presence": (
            "Your customer data shows 38% prefer evening shopping (7-10 PM). "
            "An omnichannel approach with same-day delivery could capture INR 15 lakh/month."
        ),
        "Launch Online / Omnichannel": (
            "Your customer data shows 38% prefer evening shopping (7-10 PM). "
            "An omnichannel approach with same-day delivery could capture INR 15 lakh/month."
        ),
        "improve_margins": (
            f"Price optimization across {profile.get('strongest_category', 'key categories')} "
            f"can improve gross margin by 2-4%. Start with high-elasticity products."
        ),
        "Improve Profit Margins": (
            f"Price optimization across {profile.get('strongest_category', 'key categories')} "
            f"can improve gross margin by 2-4%. Start with high-elasticity products."
        ),
        "Increase Same-Store Revenue": (
            "Cross-selling AI suggests INR 8-12 lakh/month in additional revenue "
            "from personalized product recommendations at checkout."
        ),
        "Build Customer Loyalty Program": (
            "Tiered loyalty program with AI-personalized rewards could improve "
            "retention by 18% and increase average basket size by INR 220."
        ),
    }

    for goal in profile.get("growth_goals", []):
        rec = goal_to_rec.get(goal)
        if rec:
            growth_recs.append({"goal": goal, "recommendation": rec})

    insights["priority_modules"] = priority_modules
    insights["seasonal_alerts"] = seasonal_alerts
    insights["growth_recommendations"] = growth_recs
    insights["quick_wins"] = [
        {
            "action": "Enable daily sentiment monitoring",
            "impact": "Catch service issues 48hrs before they hit revenue",
            "effort": "low",
        },
        {
            "action": "Set up automated stockout alerts",
            "impact": "Prevent INR 2-5 lakh/week in lost sales",
            "effort": "low",
        },
        {
            "action": "Activate competitor price tracking for top 50 SKUs",
            "impact": "Stay within 5% of market prices automatically",
            "effort": "medium",
        },
        {
            "action": f"Run churn prediction model on {profile.get('customer_base_size', 0):,} customers",
            "impact": "Identify at-risk customers before they leave",
            "effort": "low",
        },
    ]
    insights["overall_health_score"] = rng.randint(62, 85)
    insights["personalization_note"] = (
        f"These insights are personalized for {profile.get('name', 'you')}, "
        f"operating {profile.get('store_count', 0)} stores across "
        f"{', '.join(profile.get('primary_cities', [])[:4])}. "
        f"Your strongest category is {profile.get('strongest_category', 'N/A')} "
        f"and your top challenge is {profile.get('business_challenges', ['N/A'])[0]}."
    )

    return insights

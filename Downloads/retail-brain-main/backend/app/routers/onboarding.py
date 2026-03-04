"""Retailer DNA / Onboarding API."""

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/api/onboarding", tags=["onboarding"])


class ProfileAnswers(BaseModel):
    answers: dict


# Default options for question types that lack them
_DEFAULT_OPTIONS = {
    "biggest_challenge": [
        "Inventory management",
        "Customer retention",
        "Pricing competition",
        "Staff productivity",
        "Supply chain delays",
    ],
    "strongest_category": [
        "Menswear",
        "Womenswear",
        "Footwear",
        "Electronics",
        "Beauty",
        "Kids",
        "Accessories",
    ],
    "growth_goal": [
        "Expand to new cities",
        "Increase online sales",
        "Improve margins",
        "Launch private label",
        "Reduce costs",
    ],
    "seasonal_risk": [
        "Monsoon footfall drop",
        "Post-Diwali slump",
        "Summer overstock",
        "Year-end clearance",
        "Back-to-school rush",
    ],
    "tech_maturity": [
        "Basic (spreadsheets + POS)",
        "Intermediate (ERP + analytics)",
        "Advanced (ML models + automation)",
    ],
}


@router.get("/questions")
async def get_questions():
    """Onboarding questions — normalized with id and options for frontend."""
    from app.services.retailer_dna import get_onboarding_questions
    raw = get_onboarding_questions()
    questions = []
    for q in raw:
        qid = q.get("question_id", q.get("id", f"q_{len(questions)}"))
        question_text = q.get("question", "")
        # Use existing options, or generate defaults based on question_id
        options = q.get("options", [])
        if not options:
            for key, opts in _DEFAULT_OPTIONS.items():
                if key in qid.lower():
                    options = opts
                    break
        # If still no options, make it a text question with generic choices
        if not options and q.get("type") in ("single_select", "multi_select"):
            options = ["Option A", "Option B", "Option C"]
        questions.append({
            "id": qid,
            "question": question_text,
            "options": options,
            "type": q.get("type", "single_select"),
            "required": q.get("required", True),
        })
    return {"questions": questions}


@router.post("/profile")
async def save_profile(body: ProfileAnswers):
    from app.services.retailer_dna import save_profile
    return save_profile(body.answers)


@router.get("/profile")
async def get_profile():
    """Retailer profile — flattened for frontend."""
    from app.services.retailer_dna import get_retailer_profile
    result = get_retailer_profile()
    if isinstance(result, dict) and "profile" in result:
        return result["profile"]
    return result


@router.get("/insights")
async def get_insights():
    """Personalized insights — normalized as flat list for frontend."""
    from app.services.retailer_dna import get_personalized_insights
    raw = get_personalized_insights()

    # If already a list, normalize items
    if isinstance(raw, list):
        return [
            {
                "title": item.get("title", ""),
                "description": item.get("description", ""),
                "priority": item.get("priority", "medium"),
                "action": item.get("action", item.get("recommendation", "")),
            }
            for item in raw
        ]

    # If it's a dict with nested sections, flatten into a list of insight cards
    insights = []

    # Priority modules
    for mod in raw.get("priority_modules", []):
        if isinstance(mod, dict):
            insights.append({
                "title": mod.get("module", mod.get("title", "")),
                "description": mod.get("reason", mod.get("description", "")),
                "priority": "high",
                "action": mod.get("expected_impact", mod.get("action", "Enable this module")),
            })
        elif isinstance(mod, str):
            insights.append({"title": mod, "description": "", "priority": "high", "action": "Enable module"})

    # Quick wins
    for win in raw.get("quick_wins", []):
        if isinstance(win, dict):
            insights.append({
                "title": win.get("title", win.get("action", "")),
                "description": win.get("description", win.get("detail", "")),
                "priority": "medium",
                "action": win.get("expected_result", win.get("action", "")),
            })
        elif isinstance(win, str):
            insights.append({"title": win, "description": "", "priority": "medium", "action": "Take action"})

    # Seasonal alerts
    for alert in raw.get("seasonal_alerts", []):
        if isinstance(alert, dict):
            insights.append({
                "title": alert.get("alert", alert.get("title", "")),
                "description": alert.get("detail", alert.get("description", "")),
                "priority": alert.get("severity", "medium"),
                "action": alert.get("recommended_action", alert.get("action", "")),
            })
        elif isinstance(alert, str):
            insights.append({"title": alert, "description": "", "priority": "medium", "action": "Prepare"})

    # Growth recommendations
    for rec in raw.get("growth_recommendations", []):
        if isinstance(rec, dict):
            insights.append({
                "title": rec.get("recommendation", rec.get("title", "")),
                "description": rec.get("rationale", rec.get("description", "")),
                "priority": "low",
                "action": rec.get("first_step", rec.get("action", "")),
            })
        elif isinstance(rec, str):
            insights.append({"title": rec, "description": "", "priority": "low", "action": "Explore"})

    return insights if insights else [
        {"title": "Complete Onboarding", "description": "Answer all questions to unlock personalized AI insights", "priority": "high", "action": "Go to onboarding"},
    ]

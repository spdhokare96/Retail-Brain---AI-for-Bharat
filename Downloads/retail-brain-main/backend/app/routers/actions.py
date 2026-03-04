"""Autonomous Action Engine API — AI-generated executable action cards."""

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/api/actions", tags=["actions"])


class ActionApproval(BaseModel):
    action_id: str
    notes: str = ""


def _parse_inr(v) -> float:
    """Parse INR-formatted strings like '+Rs.4,86,000 over 3 days' → 486000."""
    if isinstance(v, (int, float)):
        return float(v)
    try:
        import re
        s = str(v)
        # Remove everything after contextual words
        for sep in ("over", "in ", "for ", "across"):
            s = s.split(sep)[0]
        # Remove currency prefixes and symbols
        s = re.sub(r'[Rr][Ss]\.?', '', s)
        s = s.replace('₹', '').replace('+', '').replace(',', '').strip()
        return float(s) if s else 0
    except (ValueError, TypeError):
        return 0


def _normalize_card(card: dict) -> dict:
    """Normalize action card to match frontend expectations."""
    c = dict(card)
    # Normalize reasoning_chain: step_number → step
    if "reasoning_chain" in c:
        c["reasoning_chain"] = [
            {"step": s.get("step_number", s.get("step", i + 1)),
             "observation": s.get("observation", ""),
             "logic": s.get("logic", ""),
             "data_point": s.get("data_point", "")}
            for i, s in enumerate(c["reasoning_chain"])
        ]
    # Normalize expected_impact: parse string values to numbers
    if "expected_impact" in c:
        ei = dict(c["expected_impact"])
        ei["revenue_impact"] = _parse_inr(ei.get("revenue_impact", 0))
        ei["cost_impact"] = _parse_inr(ei.get("cost_impact", 0))
        # confidence: backend gives 0.82, frontend shows with %, convert to 82
        conf = ei.get("confidence", 0)
        if isinstance(conf, (int, float)) and conf <= 1:
            ei["confidence"] = round(conf * 100)
        ei["risk_level"] = str(ei.get("risk_level", "medium"))
        c["expected_impact"] = ei
    return c


@router.get("")
async def get_actions():
    """All pending and recent action cards."""
    from app.services.action_engine import get_action_cards
    return [_normalize_card(c) for c in get_action_cards()]


@router.get("/summary")
async def get_action_summary():
    """Action counts by type and priority."""
    from app.services.action_engine import get_action_summary, get_action_cards
    raw = get_action_summary()
    cards = get_action_cards()
    total_rev = sum(
        _parse_inr(c.get("expected_impact", {}).get("revenue_impact", 0))
        for c in cards if c.get("status") == "pending"
    )
    return {
        "pending": raw.get("by_status", {}).get("pending", 0),
        "approved": raw.get("by_status", {}).get("approved", 0),
        "rejected": raw.get("by_status", {}).get("rejected", 0),
        "critical": raw.get("by_priority", {}).get("critical", 0),
        "total_revenue_impact": round(total_rev),
        **raw,
    }


@router.get("/pending")
async def get_pending_actions():
    """Only pending action cards needing approval."""
    from app.services.action_engine import get_action_cards
    return [_normalize_card(c) for c in get_action_cards() if c["status"] == "pending"]


@router.get("/{action_id}")
async def get_action_detail(action_id: str):
    """Single action card with full reasoning chain."""
    from app.services.action_engine import get_action_cards
    for c in get_action_cards():
        if c["id"] == action_id:
            return _normalize_card(c)
    return {"error": "Action not found"}


@router.post("/{action_id}/approve")
async def approve_action(action_id: str, body: ActionApproval = None):
    """Approve an action card for execution."""
    from app.services.action_engine import approve_action
    return approve_action(action_id)


@router.post("/{action_id}/reject")
async def reject_action(action_id: str, body: ActionApproval = None):
    """Reject an action card."""
    from app.services.action_engine import reject_action
    return reject_action(action_id)

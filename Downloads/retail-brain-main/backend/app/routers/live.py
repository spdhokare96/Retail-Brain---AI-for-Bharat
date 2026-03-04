"""Live Data Engine API — Real-time events, injection, and streaming."""

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from pydantic import BaseModel
import asyncio

router = APIRouter(prefix="/api/live", tags=["live"])


class InjectRequest(BaseModel):
    event_type: str = "custom"
    title: str = ""
    detail: str = ""
    severity: str = "info"
    icon: str = "zap"
    data: dict = {}


class ScenarioRequest(BaseModel):
    scenario: str


@router.get("/events")
async def get_events(limit: int = 50):
    """Get recent live events."""
    from app.services.live_engine import get_recent_events
    return get_recent_events(limit)


@router.get("/stats")
async def get_live_stats():
    """Real-time event statistics."""
    from app.services.live_engine import get_live_stats
    return get_live_stats()


@router.post("/generate")
async def generate_events(count: int = 5):
    """Generate a batch of new events."""
    from app.services.live_engine import generate_event_batch
    return generate_event_batch(count)


@router.post("/inject")
async def inject_event(body: InjectRequest):
    """Manually inject a custom event."""
    from app.services.live_engine import inject_event
    return inject_event(body.event_type, {
        "title": body.title,
        "detail": body.detail,
        "severity": body.severity,
        "icon": body.icon,
        **body.data,
    })


@router.post("/scenario")
async def inject_scenario(body: ScenarioRequest):
    """Inject a pre-built scenario (competitor attack, monsoon, etc.)."""
    from app.services.live_engine import inject_scenario
    return inject_scenario(body.scenario)


@router.get("/scenarios")
async def list_scenarios():
    """Available pre-built scenarios."""
    return {
        "scenarios": [
            {"id": "competitor_attack", "name": "Competitor Flash Sale", "description": "Reliance Trends launches 50% sale near your stores", "severity": "critical"},
            {"id": "monsoon_impact", "name": "Monsoon Impact", "description": "Heavy rainfall alert — footfall drops, rainwear demand spikes", "severity": "warning"},
            {"id": "demand_spike", "name": "Viral Demand Spike", "description": "Ethnic wear demand surges 340% from social media trend", "severity": "warning"},
            {"id": "churn_wave", "name": "Customer Churn Wave", "description": "Sentiment crash + premium customer churn risk", "severity": "critical"},
        ]
    }


@router.get("/injection-log")
async def get_injection_log():
    """Get all manually injected events."""
    from app.services.live_engine import get_injection_log
    return get_injection_log()


@router.websocket("/stream")
async def live_stream(websocket: WebSocket):
    """WebSocket stream of live events — pushes new events every 2-4 seconds."""
    await websocket.accept()
    try:
        from app.services.live_engine import generate_event
        import random
        while True:
            event = generate_event()
            await websocket.send_json(event)
            await asyncio.sleep(random.uniform(2, 4))
    except WebSocketDisconnect:
        pass
    except Exception:
        pass

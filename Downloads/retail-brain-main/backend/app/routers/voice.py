"""Voice-First Assistant API."""

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/api/voice", tags=["voice"])


class VoiceQuery(BaseModel):
    query: str
    store_id: str = ""


@router.post("/query")
async def process_query(body: VoiceQuery):
    """Process voice/text query and return structured response."""
    from app.services.voice_service import process_voice_query
    return process_voice_query(body.query)


@router.get("/suggestions")
async def get_suggestions():
    """Quick voice command suggestions."""
    return {
        "suggestions": [
            {"text": "What's selling fastest today?", "icon": "trending-up"},
            {"text": "Show me low stock items", "icon": "alert-triangle"},
            {"text": "Today's revenue summary", "icon": "dollar-sign"},
            {"text": "Do we need replenishment?", "icon": "package"},
            {"text": "Which store is performing best?", "icon": "award"},
            {"text": "Any anomalies detected?", "icon": "activity"},
            {"text": "Staff needed today?", "icon": "users"},
            {"text": "Show competitor activity", "icon": "eye"},
        ]
    }

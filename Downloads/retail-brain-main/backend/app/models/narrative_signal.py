"""Narrative signal model — news → retail signal extraction."""

from sqlalchemy import String, Integer, Float, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

from app.database import Base


class NarrativeSignal(Base):
    __tablename__ = "narrative_signals"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    source_url: Mapped[str] = mapped_column(String(500), default="")
    headline: Mapped[str] = mapped_column(String(500))
    event_type: Mapped[str] = mapped_column(String(100))
    location: Mapped[str] = mapped_column(String(200), default="")
    affected_store_ids: Mapped[str] = mapped_column(Text, default="[]")
    horizon_days: Mapped[int] = mapped_column(Integer, default=0)
    impact_type: Mapped[str] = mapped_column(String(50), default="neutral")
    impact_magnitude: Mapped[float] = mapped_column(Float, default=0.0)
    extracted_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    status: Mapped[str] = mapped_column(String(50), default="new")

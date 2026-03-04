"""Customer segment model — stores RFM + churn pipeline outputs."""

from sqlalchemy import String, Float, Integer, DateTime, Index
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

from app.database import Base


class CustomerSegment(Base):
    __tablename__ = "customer_segments"
    __table_args__ = (
        Index("ix_customer_segments_churn", "churn_probability"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    customer_id: Mapped[int] = mapped_column(Integer)
    segment_label: Mapped[str] = mapped_column(String(100))
    r_score: Mapped[float] = mapped_column(Float, default=0)
    f_score: Mapped[float] = mapped_column(Float, default=0)
    m_score: Mapped[float] = mapped_column(Float, default=0)
    clv_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    churn_probability: Mapped[float] = mapped_column(Float, default=0)
    churn_risk_tier: Mapped[str] = mapped_column(String(20), default="Low")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

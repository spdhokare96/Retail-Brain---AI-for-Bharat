"""Pricing models — elasticity + promotion timing pipeline outputs."""

from sqlalchemy import String, Float, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

from app.database import Base


class PriceElasticity(Base):
    __tablename__ = "price_elasticity"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    product_id: Mapped[int] = mapped_column(Integer)
    elasticity: Mapped[float] = mapped_column(Float)
    sensitivity_label: Mapped[str] = mapped_column(String(50))
    optimal_discount: Mapped[float] = mapped_column(Float, default=0)
    profit_uplift: Mapped[float] = mapped_column(Float, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class PromotionTiming(Base):
    __tablename__ = "promotion_timing"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category: Mapped[str] = mapped_column(String(100))
    month: Mapped[int] = mapped_column(Integer)
    demand_index: Mapped[float] = mapped_column(Float)
    promotion_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    recommendation: Mapped[str] = mapped_column(String(200), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

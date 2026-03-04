"""Promotion model — mirrors promotions.csv schema."""

from sqlalchemy import String, Float, Integer, Date
from sqlalchemy.orm import Mapped, mapped_column
from datetime import date as date_type

from app.database import Base


class Promotion(Base):
    __tablename__ = "promotions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    type: Mapped[str] = mapped_column(String(50), default="")
    category: Mapped[str] = mapped_column(String(100), default="")
    product_id: Mapped[int | None] = mapped_column(Integer, nullable=True)
    discount_pct: Mapped[float] = mapped_column(Float, default=0.0)
    start_date: Mapped[date_type | None] = mapped_column(Date, nullable=True)
    end_date: Mapped[date_type | None] = mapped_column(Date, nullable=True)
    tenant_id: Mapped[str] = mapped_column(String(50), default="default")

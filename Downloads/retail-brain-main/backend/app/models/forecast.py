"""Demand forecast model — stores NBEATSx prediction outputs."""

from sqlalchemy import String, Float, Integer, Date, DateTime, Index
from sqlalchemy.orm import Mapped, mapped_column
from datetime import date as date_type, datetime

from app.database import Base


class DemandForecast(Base):
    __tablename__ = "demand_forecasts"
    __table_args__ = (
        Index("ix_demand_forecasts_cat_date", "category", "forecast_date"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    category: Mapped[str] = mapped_column(String(100))
    forecast_date: Mapped[date_type] = mapped_column(Date)
    predicted_revenue: Mapped[float] = mapped_column(Float)
    lower_ci: Mapped[float | None] = mapped_column(Float, nullable=True)
    upper_ci: Mapped[float | None] = mapped_column(Float, nullable=True)
    mape: Mapped[float | None] = mapped_column(Float, nullable=True)
    model_version: Mapped[str] = mapped_column(String(50), default="nbeats_v1")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

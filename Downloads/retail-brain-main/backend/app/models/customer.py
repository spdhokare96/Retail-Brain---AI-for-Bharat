"""Customer model — mirrors customers.csv schema."""

from sqlalchemy import String, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime


from app.database import Base


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    external_id: Mapped[str] = mapped_column(String(50), default="")
    segment: Mapped[str] = mapped_column(String(50), default="")
    first_seen_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    home_store_id: Mapped[int | None] = mapped_column(Integer, nullable=True)
    tenant_id: Mapped[str] = mapped_column(String(50), default="default")

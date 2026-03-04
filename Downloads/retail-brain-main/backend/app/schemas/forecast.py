"""Forecast schemas."""

from pydantic import BaseModel


class ForecastPoint(BaseModel):
    date: str
    predicted_revenue: float
    lower_ci: float | None = None
    upper_ci: float | None = None


class CategoryForecast(BaseModel):
    category: str
    forecasts: list[ForecastPoint]


class ForecastAccuracy(BaseModel):
    category: str
    mape: float


class ForecastSignal(BaseModel):
    type: str
    label: str
    impact: str
    detail: str

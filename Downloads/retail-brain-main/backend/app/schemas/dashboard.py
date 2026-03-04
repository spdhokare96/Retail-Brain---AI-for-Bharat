"""Dashboard schemas."""

from pydantic import BaseModel


class KPIResponse(BaseModel):
    today_revenue: float
    churn_risk_count: int
    rl_agent_savings: float
    forecast_accuracy: float
    revenue_trend: float
    active_alerts: int


class AlertResponse(BaseModel):
    id: int
    type: str
    severity: str
    title: str
    body: str
    store_id: int | None
    resolved: bool
    created_at: str


class ModelHealthResponse(BaseModel):
    nbeats_mape: dict[str, float]
    churn_auc: float
    rl_accuracy: float
    emotion_f1: float


class RegionalSnapshot(BaseModel):
    region: str
    revenue: float
    store_count: int
    growth: float


class SalesTrendPoint(BaseModel):
    date: str
    revenue: float
    category: str | None = None

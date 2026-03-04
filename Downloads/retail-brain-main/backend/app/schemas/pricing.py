"""Pricing schemas."""

from pydantic import BaseModel


class ElasticityResponse(BaseModel):
    product_id: int
    category: str
    base_price: float
    cost_price: float
    margin_pct: float
    elasticity: float
    sensitivity_label: str


class OptimalDiscountResponse(BaseModel):
    product_id: int
    category: str
    optimal_discount_pct: float
    profit_uplift_pct: float
    revenue_uplift_pct: float
    recommendation: str


class DiscountSensitivity(BaseModel):
    category: str
    discount_pct: float
    profit_index: float
    qty_uplift_pct: float


class TimingResponse(BaseModel):
    category: str
    month: int
    demand_index: float
    promotion_score: float
    timing_recommendation: str


class CannibalizationResponse(BaseModel):
    category: str
    subcategory: str
    avg_cannibalization_pct: float
    risk_label: str


class RLRecommendation(BaseModel):
    product_id: int
    current_price: float
    recommended_price: float
    action: str
    confidence: float
    reasoning: str


class RLStatus(BaseModel):
    episodes: int
    epsilon: float
    avg_reward: float
    status: str

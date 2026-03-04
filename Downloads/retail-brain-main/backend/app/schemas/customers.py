"""Customer schemas."""

from pydantic import BaseModel


class SegmentSummary(BaseModel):
    segment: str
    customer_count: int
    avg_recency: float
    avg_frequency: float
    avg_monetary: float
    avg_churn_probability: float
    pct_of_total: float


class ChurnDistribution(BaseModel):
    risk_tier: str
    count: int
    percentage: float


class CategoryAffinity(BaseModel):
    segment: str
    category: str
    share_of_wallet: float


class RecommendationResponse(BaseModel):
    segment: str
    recommended_timing: str
    recommended_action: str
    top_affinity_category: str

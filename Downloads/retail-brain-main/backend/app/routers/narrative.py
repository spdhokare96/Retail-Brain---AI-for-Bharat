"""Narrative Intelligence API — News signals + NLP extraction."""

from fastapi import APIRouter

router = APIRouter(prefix="/api/narrative", tags=["narrative"])


@router.get("/signals")
async def get_signals():
    """Extracted retail signals from news."""
    return [
        {
            "id": 1,
            "headline": "Pune Metro Phase 2: Kothrud station construction begins",
            "event_type": "infrastructure",
            "location": "Pune, Maharashtra",
            "affected_stores": ["Store #12", "Store #23", "Store #45"],
            "horizon_days": 240,
            "impact_type": "positive",
            "impact_magnitude": 0.15,
            "source": "Pune Municipal Corporation Gazette",
            "extracted_at": "2026-03-02T06:00:00Z",
            "causal_chain": "Metro construction → increased foot traffic → higher walk-in sales → expand inventory pre-opening",
            "prep_plan": "Increase inventory for Home & Electronics categories at 3 affected stores by 15% starting Month 6",
        },
        {
            "id": 2,
            "headline": "Maharashtra announces new retail FDI policy — 100% FDI in single-brand retail",
            "event_type": "regulatory",
            "location": "Maharashtra",
            "affected_stores": ["All Maharashtra stores"],
            "horizon_days": 365,
            "impact_type": "neutral",
            "impact_magnitude": 0.05,
            "source": "Economic Times",
            "extracted_at": "2026-03-01T14:00:00Z",
            "causal_chain": "FDI policy → increased competition from global brands → prepare differentiation strategy",
            "prep_plan": "Strengthen private label offerings and loyalty program before Q3",
        },
        {
            "id": 3,
            "headline": "Monsoon forecast: Above-normal rainfall expected in Western Maharashtra",
            "event_type": "weather",
            "location": "Western Maharashtra",
            "affected_stores": ["Store #12", "Store #23", "Store #34", "Store #45", "Store #56"],
            "horizon_days": 90,
            "impact_type": "negative",
            "impact_magnitude": -0.08,
            "source": "IMD Forecast",
            "extracted_at": "2026-03-01T10:00:00Z",
            "causal_chain": "Heavy rainfall → reduced footfall in standalone stores → shift marketing to online → stock rain-related products",
            "prep_plan": "Increase online promotion budget by 20% for affected store regions; stock umbrellas, raincoats in Home category",
        },
        {
            "id": 4,
            "headline": "Samsung announces major product launch event for Indian market",
            "event_type": "competitor",
            "location": "Pan-India",
            "affected_stores": ["All stores"],
            "horizon_days": 30,
            "impact_type": "negative",
            "impact_magnitude": -0.12,
            "source": "Business Standard",
            "extracted_at": "2026-02-28T08:00:00Z",
            "causal_chain": "Competitor launch → customer wait-and-watch for Electronics → short-term dip → counter with bundled offers",
            "prep_plan": "Prepare competitive bundle pricing on ByteWave and TechNova brands; accelerate loyalty program enrollment",
        },
    ]


@router.get("/news-feed")
async def get_news_feed():
    """Live news feed with NLP extraction overlay."""
    return [
        {
            "title": "India retail market to hit $2 trillion by 2032: Report",
            "source": "Mint",
            "published_at": "2026-03-03T08:00:00Z",
            "url": "https://example.com/news/1",
            "entities": ["India", "retail", "$2 trillion"],
            "sentiment": "positive",
            "relevance_score": 0.82,
        },
        {
            "title": "Rising raw material costs squeeze electronics margins",
            "source": "Economic Times",
            "published_at": "2026-03-02T14:00:00Z",
            "url": "https://example.com/news/2",
            "entities": ["Electronics", "raw materials", "margins"],
            "sentiment": "negative",
            "relevance_score": 0.91,
        },
        {
            "title": "Holi 2026: Retailers expect 25% jump in FMCG sales",
            "source": "Business Standard",
            "published_at": "2026-03-02T10:00:00Z",
            "url": "https://example.com/news/3",
            "entities": ["Holi", "FMCG", "sales", "25%"],
            "sentiment": "positive",
            "relevance_score": 0.95,
        },
    ]

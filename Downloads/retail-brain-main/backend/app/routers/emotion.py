"""Emotional Commerce API — Emotion analysis from reviews."""

from fastapi import APIRouter

router = APIRouter(prefix="/api/emotion", tags=["emotion"])


@router.get("/distribution")
async def get_emotion_distribution():
    """Emotion breakdown across all reviews."""
    return [
        {"emotion": "joy", "mapped": "Delight", "count": 3420, "percentage": 34.2, "color": "#00E5A0"},
        {"emotion": "surprise", "mapped": "Excitement", "count": 1890, "percentage": 18.9, "color": "#F5A623"},
        {"emotion": "neutral", "mapped": "Neutral", "count": 2100, "percentage": 21.0, "color": "#5A607A"},
        {"emotion": "sadness", "mapped": "Regret", "count": 1250, "percentage": 12.5, "color": "#00D4FF"},
        {"emotion": "anger", "mapped": "Frustration", "count": 840, "percentage": 8.4, "color": "#FF5F5F"},
        {"emotion": "fear", "mapped": "Anxiety", "count": 500, "percentage": 5.0, "color": "#9B6FFF"},
    ]


@router.get("/products")
async def get_emotion_products():
    """Top trigger products per emotion."""
    return {
        "joy": [
            {"product": "ByteWave Tablets OH-1", "category": "Electronics", "count": 245, "intensity": 0.92},
            {"product": "LuxeGlow Serum BT-5", "category": "Beauty", "count": 198, "intensity": 0.88},
            {"product": "CozyNest Blanket HM-3", "category": "Home", "count": 167, "intensity": 0.85},
        ],
        "anger": [
            {"product": "TechNova Charger EL-12", "category": "Electronics", "count": 89, "intensity": 0.78},
            {"product": "FitWear Sneakers CL-7", "category": "Clothing", "count": 67, "intensity": 0.71},
        ],
        "surprise": [
            {"product": "AromaBliss Candle HM-9", "category": "Home", "count": 156, "intensity": 0.86},
            {"product": "PureVita Moisturizer BT-2", "category": "Beauty", "count": 134, "intensity": 0.82},
        ],
        "sadness": [
            {"product": "BasicTee CL-1", "category": "Clothing", "count": 98, "intensity": 0.65},
        ],
        "fear": [
            {"product": "DataSafe USB EL-22", "category": "Electronics", "count": 45, "intensity": 0.59},
        ],
    }


@router.get("/timeline")
async def get_emotion_timeline():
    """Emotion trends week over week."""
    weeks = ["W1 Feb", "W2 Feb", "W3 Feb", "W4 Feb", "W1 Mar"]
    emotions = ["joy", "surprise", "neutral", "sadness", "anger"]
    base = {"joy": 32, "surprise": 18, "neutral": 22, "sadness": 14, "anger": 10}

    return [
        {
            "week": w,
            **{
                e: round(base[e] + (i * 0.5 if e == "joy" else -i * 0.3 if e == "anger" else 0), 1)
                for e in emotions
            },
        }
        for i, w in enumerate(weeks)
    ]


@router.get("/recommendations")
async def get_emotion_recommendations():
    """AI recommendations per dominant emotion."""
    return [
        {
            "emotion": "Delight",
            "recommendation": "Amplify through referral program — delighted customers are 3.2x more likely to refer",
            "action": "Launch targeted referral campaign for top-joy products",
            "expected_impact": "+12% referral revenue",
        },
        {
            "emotion": "Frustration",
            "recommendation": "Prioritize quality improvements on TechNova Charger — highest frustration trigger",
            "action": "Escalate to supplier QA team; add extended warranty option",
            "expected_impact": "-35% returns in Electronics accessories",
        },
        {
            "emotion": "Excitement",
            "recommendation": "Surprise-triggering products perform well in discovery-based promotions",
            "action": "Feature AromaBliss Candle in 'Staff Picks' homepage section",
            "expected_impact": "+18% conversion on featured products",
        },
    ]

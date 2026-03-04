"""CSV Importer — Imports existing pipeline CSVs into the database."""

import csv
from pathlib import Path
from datetime import datetime, date

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text, select

from app.config import settings
from app.database import async_session, engine, Base
from app.models import (
    Store, Product, Promotion, DemandForecast,
    CustomerSegment, PriceElasticity, PromotionTiming, Alert,
)


DATA_DIR = Path(settings.data_dir)


def _read_csv(filepath: Path) -> list[dict]:
    """Read a CSV file and return list of dicts."""
    if not filepath.exists():
        print(f"  [SKIP] {filepath} not found")
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def _safe_float(val: str, default: float = 0.0) -> float:
    try:
        return float(val) if val else default
    except (ValueError, TypeError):
        return default


def _safe_int(val: str, default: int = 0) -> int:
    try:
        return int(float(val)) if val else default
    except (ValueError, TypeError):
        return default


def _safe_date(val: str) -> date | None:
    if not val:
        return None
    try:
        return datetime.strptime(val, "%Y-%m-%d").date()
    except ValueError:
        return None


async def import_stores(session: AsyncSession):
    """Import stores.csv."""
    rows = _read_csv(DATA_DIR / "stores.csv")
    if not rows:
        return
    print(f"  Importing {len(rows)} stores...")
    for row in rows:
        store = Store(
            id=_safe_int(row.get("store_id")),
            name=row.get("store_name", ""),
            type=row.get("store_type", ""),
            city=row.get("city", ""),
            state=row.get("state", ""),
            country=row.get("country", "India"),
            lat=_safe_float(row.get("lat", "0")),
            lng=_safe_float(row.get("lng", "0")),
        )
        session.add(store)
    await session.commit()


async def import_products(session: AsyncSession):
    """Import products.csv."""
    rows = _read_csv(DATA_DIR / "products.csv")
    if not rows:
        return
    print(f"  Importing {len(rows)} products...")
    for row in rows:
        product = Product(
            id=_safe_int(row.get("product_id")),
            name=row.get("product_name", ""),
            category=row.get("category", ""),
            subcategory=row.get("subcategory", ""),
            base_price=_safe_float(row.get("base_price")),
            cost=_safe_float(row.get("cost_price")),
            brand=row.get("brand", ""),
        )
        session.add(product)
    await session.commit()


async def import_promotions(session: AsyncSession):
    """Import promotions.csv."""
    rows = _read_csv(DATA_DIR / "promotions.csv")
    if not rows:
        return
    print(f"  Importing {len(rows)} promotions...")
    for row in rows:
        promo = Promotion(
            id=_safe_int(row.get("promo_id")),
            name=row.get("promo_type", "promotion"),
            type=row.get("promo_type", ""),
            category=row.get("category", ""),
            product_id=_safe_int(row.get("product_id")) or None,
            discount_pct=_safe_float(row.get("discount_pct")),
            start_date=_safe_date(row.get("start_date", "")),
            end_date=_safe_date(row.get("end_date", "")),
        )
        session.add(promo)
    await session.commit()


async def import_forecasts(session: AsyncSession):
    """Import forecasts/forecast_results.csv."""
    rows = _read_csv(DATA_DIR / "forecasts" / "forecast_results.csv")
    if not rows:
        return
    print(f"  Importing {len(rows)} forecast rows...")
    for row in rows:
        forecast = DemandForecast(
            category=row.get("category", ""),
            forecast_date=_safe_date(row.get("date", "")),
            predicted_revenue=_safe_float(row.get("predicted_revenue")),
        )
        session.add(forecast)
    await session.commit()


async def import_customer_segments(session: AsyncSession):
    """Import customer_intelligence/segment_summary.csv as segment records."""
    rows = _read_csv(DATA_DIR / "customer_intelligence" / "segment_summary.csv")
    if not rows:
        return
    print(f"  Importing {len(rows)} customer segments...")
    cid = 1
    for row in rows:
        count = _safe_int(row.get("customer_count", "1"))
        seg = CustomerSegment(
            id=cid,
            customer_id=0,
            segment_label=row.get("segment", ""),
            r_score=_safe_float(row.get("avg_recency")),
            f_score=_safe_float(row.get("avg_frequency")),
            m_score=_safe_float(row.get("avg_monetary")),
            churn_probability=_safe_float(row.get("avg_churn_probability")),
            churn_risk_tier="High" if _safe_float(row.get("avg_churn_probability")) > 0.3 else "Low",
        )
        session.add(seg)
        cid += 1
    await session.commit()


async def import_price_elasticity(session: AsyncSession):
    """Import pricing_optimization/price_elasticity.csv."""
    rows = _read_csv(DATA_DIR / "pricing_optimization" / "price_elasticity.csv")
    if not rows:
        return
    print(f"  Importing {len(rows)} price elasticity rows...")
    # Also load optimal discounts for merge
    discount_rows = _read_csv(DATA_DIR / "pricing_optimization" / "optimal_discounts.csv")
    discount_map = {}
    for dr in discount_rows:
        pid = _safe_int(dr.get("product_id"))
        discount_map[pid] = {
            "optimal_discount": _safe_float(dr.get("optimal_discount_pct")),
            "profit_uplift": _safe_float(dr.get("profit_uplift_pct")),
        }

    for row in rows:
        pid = _safe_int(row.get("product_id"))
        dm = discount_map.get(pid, {})
        pe = PriceElasticity(
            product_id=pid,
            elasticity=_safe_float(row.get("elasticity_final")),
            sensitivity_label=row.get("elasticity_label", ""),
            optimal_discount=dm.get("optimal_discount", 0),
            profit_uplift=dm.get("profit_uplift", 0),
        )
        session.add(pe)
    await session.commit()


async def import_promotion_timing(session: AsyncSession):
    """Import pricing_optimization/promotion_timing.csv."""
    rows = _read_csv(DATA_DIR / "pricing_optimization" / "promotion_timing.csv")
    if not rows:
        return
    print(f"  Importing {len(rows)} promotion timing rows...")
    for row in rows:
        pt = PromotionTiming(
            category=row.get("category", ""),
            month=_safe_int(row.get("month")),
            demand_index=_safe_float(row.get("demand_index")),
            promotion_score=_safe_float(row.get("promotion_score")),
            recommendation=row.get("timing_recommendation", ""),
        )
        session.add(pt)
    await session.commit()


async def seed_demo_alerts(session: AsyncSession):
    """Seed realistic demo alerts."""
    alerts = [
        Alert(
            type="anomaly", severity="high",
            title="Electronics revenue dropped 23% in Pune stores",
            body="Isolation Forest detected unusual revenue decline across 6 Pune-region stores over the last 48 hours.",
            store_id=12,
        ),
        Alert(
            type="stockout", severity="critical",
            title="ByteWave Tablets stock critical — 3 stores below safety level",
            body="Forecasted demand for Electronics exceeds current inventory at stores #12, #34, #67.",
            store_id=34,
        ),
        Alert(
            type="churn", severity="medium",
            title="142 high-value customers flagged for churn this week",
            body="Random Forest model predicts 142 customers with >70% churn probability in the next 30 days.",
        ),
        Alert(
            type="pricing", severity="low",
            title="RL Agent found 18 margin optimization opportunities",
            body="Q-learning agent identified 18 products with suboptimal pricing after 14,200 training episodes.",
        ),
        Alert(
            type="narrative", severity="medium",
            title="New metro station announced near 3 FreshMart stores",
            body="Pune Municipal Corporation notice: metro Phase 2 station at Kothrud — 8-month horizon. Stores #12, #23, #45 within 1km.",
        ),
    ]
    for alert in alerts:
        session.add(alert)
    await session.commit()


async def run_import():
    """Run the full CSV import pipeline."""
    print("Retail Brain OS — CSV Import")
    print("=" * 40)

    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("[OK] Database tables created")

    async with async_session() as session:
        # Check if data already imported
        result = await session.execute(text("SELECT COUNT(*) FROM products"))
        count = result.scalar()
        if count and count > 0:
            print(f"[SKIP] Database already has {count} products — skipping import")
            return

        await import_stores(session)
        await import_products(session)
        await import_promotions(session)
        await import_forecasts(session)
        await import_customer_segments(session)
        await import_price_elasticity(session)
        await import_promotion_timing(session)
        await seed_demo_alerts(session)

    print("=" * 40)
    print("[DONE] All data imported successfully")


if __name__ == "__main__":
    import asyncio
    asyncio.run(run_import())

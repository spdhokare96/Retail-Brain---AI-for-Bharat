"""Dynamic Retail Data API — Hierarchical product/category management."""

from fastapi import APIRouter

router = APIRouter(prefix="/api/retail", tags=["retail-data"])


@router.get("/hierarchy")
async def get_hierarchy():
    """Full retail hierarchy: Organization → Region → Store → Category → Product."""
    from app.services.data_generator import get_retail_hierarchy
    return get_retail_hierarchy()


@router.get("/categories")
async def get_categories():
    """All categories with product counts."""
    from app.services.data_generator import get_retail_hierarchy
    hierarchy = get_retail_hierarchy()
    return hierarchy.get("categories", [])


@router.get("/categories/{category_name}/products")
async def get_category_products(category_name: str):
    """Products within a specific category."""
    from app.services.data_generator import get_dynamic_products
    products = get_dynamic_products()
    filtered = [p for p in products if p["category"].lower() == category_name.lower()]
    return {"category": category_name, "products": filtered, "count": len(filtered)}


@router.get("/products")
async def get_all_products():
    """All dynamic products with full attributes."""
    from app.services.data_generator import get_dynamic_products
    return get_dynamic_products()


@router.get("/products/{product_id}")
async def get_product(product_id: str):
    """Single product detail with SKU variants."""
    from app.services.data_generator import get_dynamic_products
    products = get_dynamic_products()
    product = next((p for p in products if p["product_id"] == product_id), None)
    if not product:
        return {"error": "Product not found"}
    return product


@router.get("/stores")
async def get_stores():
    """All stores with region mapping."""
    from app.services.data_generator import get_dynamic_stores
    return get_dynamic_stores()


@router.get("/stores/{store_id}")
async def get_store(store_id: str):
    """Single store detail."""
    from app.services.data_generator import get_dynamic_stores
    stores = get_dynamic_stores()
    store = next((s for s in stores if s["store_id"] == store_id), None)
    if not store:
        return {"error": "Store not found"}
    return store


@router.get("/sales-history")
async def get_sales_history(days: int = 30):
    """Aggregated sales history."""
    from app.services.data_generator import get_sales_history
    history = get_sales_history()
    return history[-days:] if len(history) > days else history


@router.get("/weather-signals")
async def get_weather_signals():
    """Weather impact signals per city."""
    from app.services.data_generator import get_weather_signals
    return get_weather_signals()


@router.get("/inventory-movements")
async def get_inventory_movements():
    """Daily inventory in/out per store."""
    from app.services.data_generator import get_inventory_movements
    return get_inventory_movements()


@router.get("/promotions")
async def get_promotions():
    """Active and historical promotions."""
    from app.services.data_generator import get_dynamic_promotions
    return get_dynamic_promotions()

"""Dynamic Retail Data Generator — Creates realistic synthetic retail data.

Generates interconnected, reproducible retail data for the Retail Brain OS
platform when no real data exists. Data follows the hierarchy:

    Organization -> Region -> Store -> Category -> Product -> SKU/Variant

All generated data is cached via @lru_cache so it is computed once and reused.
Uses a fixed random seed (42) for full reproducibility across restarts.
"""

import random
import hashlib
import math
from datetime import datetime, timedelta
from functools import lru_cache
from typing import Any

from app.config import settings

# ---------------------------------------------------------------------------
# Reproducibility
# ---------------------------------------------------------------------------
_RNG = random.Random(42)


def _seed_for(key: str) -> int:
    """Deterministic seed derived from an arbitrary string key."""
    return int(hashlib.md5(key.encode()).hexdigest()[:8], 16)


def _seeded_rng(key: str) -> random.Random:
    """Return a new Random instance seeded deterministically from *key*."""
    return random.Random(_seed_for(key))


# ---------------------------------------------------------------------------
# Constants — Geography
# ---------------------------------------------------------------------------
ORGANIZATION = {
    "id": "org_retail_brain",
    "name": "Retail Brain India Pvt. Ltd.",
    "currency": "INR",
    "country": "India",
}

REGIONS: dict[str, list[str]] = {
    "West": ["Mumbai", "Pune", "Ahmedabad", "Surat"],
    "South": ["Bangalore", "Chennai", "Hyderabad", "Kochi"],
    "North": ["Delhi", "Jaipur", "Lucknow", "Chandigarh"],
    "East": ["Kolkata", "Bhubaneswar", "Patna", "Guwahati"],
}

# City metadata: (state, lat, lng, avg_temp_C, monsoon_months)
CITY_META: dict[str, dict[str, Any]] = {
    "Mumbai":       {"state": "Maharashtra",    "lat": 19.076,  "lng": 72.877,  "avg_temp": 30, "monsoon": [6, 7, 8, 9]},
    "Pune":         {"state": "Maharashtra",    "lat": 18.520,  "lng": 73.856,  "avg_temp": 28, "monsoon": [6, 7, 8, 9]},
    "Ahmedabad":    {"state": "Gujarat",        "lat": 23.022,  "lng": 72.571,  "avg_temp": 32, "monsoon": [7, 8, 9]},
    "Surat":        {"state": "Gujarat",        "lat": 21.170,  "lng": 72.831,  "avg_temp": 31, "monsoon": [7, 8, 9]},
    "Bangalore":    {"state": "Karnataka",      "lat": 12.971,  "lng": 77.594,  "avg_temp": 26, "monsoon": [6, 7, 8, 9, 10]},
    "Chennai":      {"state": "Tamil Nadu",     "lat": 13.082,  "lng": 80.270,  "avg_temp": 33, "monsoon": [10, 11, 12]},
    "Hyderabad":    {"state": "Telangana",      "lat": 17.385,  "lng": 78.486,  "avg_temp": 30, "monsoon": [7, 8, 9]},
    "Kochi":        {"state": "Kerala",         "lat": 9.931,   "lng": 76.267,  "avg_temp": 29, "monsoon": [6, 7, 8, 9]},
    "Delhi":        {"state": "Delhi",          "lat": 28.613,  "lng": 77.209,  "avg_temp": 28, "monsoon": [7, 8, 9]},
    "Jaipur":       {"state": "Rajasthan",      "lat": 26.912,  "lng": 75.787,  "avg_temp": 30, "monsoon": [7, 8, 9]},
    "Lucknow":      {"state": "Uttar Pradesh",  "lat": 26.846,  "lng": 80.946,  "avg_temp": 28, "monsoon": [7, 8, 9]},
    "Chandigarh":   {"state": "Chandigarh",     "lat": 30.733,  "lng": 76.779,  "avg_temp": 26, "monsoon": [7, 8, 9]},
    "Kolkata":      {"state": "West Bengal",    "lat": 22.572,  "lng": 88.363,  "avg_temp": 30, "monsoon": [6, 7, 8, 9]},
    "Bhubaneswar":  {"state": "Odisha",         "lat": 20.296,  "lng": 85.824,  "avg_temp": 30, "monsoon": [7, 8, 9]},
    "Patna":        {"state": "Bihar",          "lat": 25.612,  "lng": 85.144,  "avg_temp": 29, "monsoon": [7, 8, 9]},
    "Guwahati":     {"state": "Assam",          "lat": 26.144,  "lng": 91.736,  "avg_temp": 26, "monsoon": [6, 7, 8, 9, 10]},
}

STORE_TYPES = ["Flagship", "Mall Outlet", "High Street", "Neighbourhood", "Express"]

# ---------------------------------------------------------------------------
# Constants — Product Catalogue
# ---------------------------------------------------------------------------
# Each category maps to a list of (product_name, brand, price_low, price_high,
# cost_ratio_low, cost_ratio_high, sizes, colors).
# cost_ratio is cost/price — used to derive realistic margins.

CATEGORIES: dict[str, list[dict[str, Any]]] = {
    "Menswear": [
        {"name": "Classic Oxford Shirt",         "brand": "Raymond",      "price": (1299, 2499), "cost_ratio": (0.38, 0.48), "sizes": ["S", "M", "L", "XL", "XXL"], "colors": ["White", "Sky Blue", "Pink", "Navy"]},
        {"name": "Slim Fit Chinos",              "brand": "Allen Solly",  "price": (1499, 2999), "cost_ratio": (0.40, 0.50), "sizes": ["30", "32", "34", "36", "38"], "colors": ["Khaki", "Navy", "Olive", "Charcoal"]},
        {"name": "Cotton Polo T-Shirt",          "brand": "US Polo",      "price": (799, 1599),  "cost_ratio": (0.35, 0.45), "sizes": ["S", "M", "L", "XL"], "colors": ["Red", "White", "Black", "Green", "Navy"]},
        {"name": "Formal Blazer",                "brand": "Park Avenue",  "price": (3999, 7999), "cost_ratio": (0.42, 0.52), "sizes": ["38", "40", "42", "44"], "colors": ["Black", "Navy", "Charcoal"]},
        {"name": "Denim Jeans Straight Fit",     "brand": "Levi's",       "price": (1999, 3499), "cost_ratio": (0.40, 0.50), "sizes": ["30", "32", "34", "36", "38"], "colors": ["Indigo", "Dark Wash", "Light Wash", "Black"]},
        {"name": "Linen Kurta",                  "brand": "Fabindia",     "price": (1199, 2499), "cost_ratio": (0.36, 0.46), "sizes": ["S", "M", "L", "XL", "XXL"], "colors": ["White", "Beige", "Light Blue", "Sage"]},
        {"name": "Track Pants",                  "brand": "HRX",          "price": (899, 1599),  "cost_ratio": (0.34, 0.44), "sizes": ["S", "M", "L", "XL"], "colors": ["Black", "Grey", "Navy"]},
        {"name": "Casual Check Shirt",           "brand": "Peter England","price": (999, 1899),  "cost_ratio": (0.38, 0.48), "sizes": ["S", "M", "L", "XL", "XXL"], "colors": ["Blue Check", "Red Check", "Green Check"]},
    ],
    "Womenswear": [
        {"name": "Embroidered Anarkali Kurta",   "brand": "Biba",         "price": (1499, 3499), "cost_ratio": (0.36, 0.46), "sizes": ["XS", "S", "M", "L", "XL"], "colors": ["Maroon", "Teal", "Mustard", "Pink"]},
        {"name": "Silk Saree — Banarasi",        "brand": "Nalli",        "price": (4999, 12999),"cost_ratio": (0.45, 0.55), "sizes": ["Free"], "colors": ["Red & Gold", "Green & Gold", "Blue & Silver", "Purple & Gold"]},
        {"name": "High-Waist Palazzo Pants",     "brand": "Global Desi",  "price": (899, 1799),  "cost_ratio": (0.35, 0.45), "sizes": ["S", "M", "L", "XL"], "colors": ["Black", "White", "Printed", "Olive"]},
        {"name": "Cotton Printed Kurti",         "brand": "W",            "price": (699, 1499),  "cost_ratio": (0.32, 0.42), "sizes": ["XS", "S", "M", "L", "XL", "XXL"], "colors": ["Blue Print", "Yellow Print", "Pink Print", "White"]},
        {"name": "Denim Jacket Crop",            "brand": "Only",         "price": (1999, 3299), "cost_ratio": (0.40, 0.50), "sizes": ["XS", "S", "M", "L"], "colors": ["Light Wash", "Dark Wash", "Black"]},
        {"name": "Georgette Party Gown",         "brand": "Zara",         "price": (2999, 6999), "cost_ratio": (0.42, 0.52), "sizes": ["XS", "S", "M", "L", "XL"], "colors": ["Black", "Wine", "Navy", "Emerald"]},
        {"name": "Churidar Legging",             "brand": "Aurelia",      "price": (399, 799),   "cost_ratio": (0.30, 0.40), "sizes": ["S", "M", "L", "XL", "XXL"], "colors": ["Black", "White", "Skin", "Maroon", "Navy"]},
        {"name": "Rayon A-Line Dress",           "brand": "AND",          "price": (1299, 2799), "cost_ratio": (0.38, 0.48), "sizes": ["XS", "S", "M", "L", "XL"], "colors": ["Floral", "Solid Navy", "Solid Black", "Stripe"]},
        {"name": "Sports Bra & Legging Set",     "brand": "HRX",          "price": (1499, 2499), "cost_ratio": (0.36, 0.46), "sizes": ["XS", "S", "M", "L", "XL"], "colors": ["Black", "Grey", "Teal", "Pink"]},
    ],
    "Kids": [
        {"name": "Boys Cartoon T-Shirt",         "brand": "Max Kids",     "price": (399, 799),   "cost_ratio": (0.30, 0.40), "sizes": ["2-3Y", "4-5Y", "6-7Y", "8-9Y", "10-11Y"], "colors": ["Red", "Blue", "Yellow", "Green"]},
        {"name": "Girls Frock — Floral Print",   "brand": "Mothercare",   "price": (699, 1499),  "cost_ratio": (0.34, 0.44), "sizes": ["2-3Y", "4-5Y", "6-7Y", "8-9Y"], "colors": ["Pink Floral", "White Floral", "Blue Floral"]},
        {"name": "Kids Denim Shorts",            "brand": "H&M Kids",     "price": (499, 999),   "cost_ratio": (0.32, 0.42), "sizes": ["3-4Y", "5-6Y", "7-8Y", "9-10Y"], "colors": ["Blue", "Light Wash", "Black"]},
        {"name": "School Uniform Set",           "brand": "Gini & Jony",  "price": (799, 1599),  "cost_ratio": (0.38, 0.48), "sizes": ["4-5Y", "6-7Y", "8-9Y", "10-11Y", "12-13Y"], "colors": ["White & Navy", "White & Grey"]},
        {"name": "Kids Ethnic Kurta Pajama",     "brand": "Fabindia Kids","price": (999, 1999),  "cost_ratio": (0.36, 0.46), "sizes": ["2-3Y", "4-5Y", "6-7Y", "8-9Y", "10-11Y"], "colors": ["White", "Beige", "Light Blue", "Pink"]},
        {"name": "Boys Cargo Joggers",           "brand": "UCB Kids",     "price": (699, 1299),  "cost_ratio": (0.34, 0.44), "sizes": ["4-5Y", "6-7Y", "8-9Y", "10-11Y"], "colors": ["Olive", "Grey", "Navy", "Black"]},
        {"name": "Girls Lehenga Choli Set",      "brand": "Biba Girls",   "price": (1299, 2999), "cost_ratio": (0.38, 0.48), "sizes": ["2-3Y", "4-5Y", "6-7Y", "8-9Y"], "colors": ["Red & Gold", "Pink & Silver", "Blue & Gold"]},
    ],
    "Footwear": [
        {"name": "Men's Leather Formal Shoes",   "brand": "Hush Puppies", "price": (2999, 5499), "cost_ratio": (0.42, 0.52), "sizes": ["7", "8", "9", "10", "11"], "colors": ["Black", "Brown", "Tan"]},
        {"name": "Women's Block Heel Sandals",   "brand": "Metro",        "price": (1499, 2999), "cost_ratio": (0.38, 0.48), "sizes": ["5", "6", "7", "8"], "colors": ["Black", "Gold", "Rose Gold", "Red"]},
        {"name": "Unisex Sports Running Shoes",  "brand": "Nike",         "price": (3499, 7999), "cost_ratio": (0.45, 0.55), "sizes": ["6", "7", "8", "9", "10", "11"], "colors": ["Black/White", "Grey/Neon", "Blue/White", "All Black"]},
        {"name": "Men's Canvas Sneakers",        "brand": "Puma",         "price": (1999, 3499), "cost_ratio": (0.40, 0.50), "sizes": ["7", "8", "9", "10", "11"], "colors": ["White", "Black", "Navy", "Red"]},
        {"name": "Women's Kolhapuri Chappals",   "brand": "Bata",         "price": (599, 1299),  "cost_ratio": (0.32, 0.42), "sizes": ["5", "6", "7", "8"], "colors": ["Brown", "Tan", "Red", "Black"]},
        {"name": "Kids Velcro Sneakers",         "brand": "Liberty",      "price": (699, 1299),  "cost_ratio": (0.34, 0.44), "sizes": ["10C", "11C", "12C", "13C", "1", "2", "3"], "colors": ["Blue/White", "Pink/White", "Black/Red"]},
        {"name": "Men's Slip-On Loafers",        "brand": "Woodland",     "price": (1999, 3999), "cost_ratio": (0.40, 0.50), "sizes": ["7", "8", "9", "10", "11"], "colors": ["Brown", "Tan", "Black"]},
        {"name": "Women's Ethnic Juttis",        "brand": "Fizzy Goblet", "price": (1299, 2999), "cost_ratio": (0.36, 0.46), "sizes": ["5", "6", "7", "8"], "colors": ["Gold Embroidered", "Silver Mirror", "Pink Thread", "Multi"]},
    ],
    "Accessories": [
        {"name": "Leather Messenger Bag",        "brand": "Hidesign",     "price": (2999, 5999), "cost_ratio": (0.40, 0.50), "sizes": ["Standard"], "colors": ["Brown", "Tan", "Black"]},
        {"name": "Analogue Wrist Watch",         "brand": "Titan",        "price": (2499, 7999), "cost_ratio": (0.42, 0.52), "sizes": ["Standard"], "colors": ["Silver/White", "Gold/Black", "Rose Gold", "Black/Black"]},
        {"name": "UV Protection Sunglasses",     "brand": "Ray-Ban",      "price": (3999, 8999), "cost_ratio": (0.45, 0.55), "sizes": ["Standard"], "colors": ["Black", "Tortoise", "Gold", "Gunmetal"]},
        {"name": "Printed Silk Scarf",           "brand": "FabIndia",     "price": (699, 1499),  "cost_ratio": (0.34, 0.44), "sizes": ["Standard"], "colors": ["Paisley Red", "Floral Blue", "Abstract", "Geometric"]},
        {"name": "Men's Leather Belt",           "brand": "Woodland",     "price": (799, 1999),  "cost_ratio": (0.36, 0.46), "sizes": ["S", "M", "L", "XL"], "colors": ["Black", "Brown", "Tan"]},
        {"name": "Women's Clutch Purse",         "brand": "Baggit",       "price": (999, 2499),  "cost_ratio": (0.36, 0.46), "sizes": ["Standard"], "colors": ["Black", "Red", "Gold", "Silver"]},
        {"name": "Cotton Tote Bag",              "brand": "Chumbak",      "price": (499, 999),   "cost_ratio": (0.30, 0.40), "sizes": ["Standard"], "colors": ["Printed A", "Printed B", "Plain White", "Plain Black"]},
        {"name": "Stainless Steel Water Bottle",  "brand": "Milton",       "price": (499, 1199),  "cost_ratio": (0.34, 0.44), "sizes": ["500ml", "750ml", "1L"], "colors": ["Steel", "Black", "Blue", "Pink"]},
    ],
    "Beauty": [
        {"name": "Matte Liquid Lipstick",        "brand": "Lakme",        "price": (299, 699),   "cost_ratio": (0.25, 0.35), "sizes": ["Standard"], "colors": ["Red Rage", "Nude Pink", "Berry Crush", "Mauve", "Coral"]},
        {"name": "Vitamin C Face Serum 30ml",    "brand": "Plum",         "price": (499, 999),   "cost_ratio": (0.28, 0.38), "sizes": ["30ml"], "colors": ["Standard"]},
        {"name": "Charcoal Face Wash 100ml",     "brand": "mCaffeine",    "price": (349, 549),   "cost_ratio": (0.26, 0.36), "sizes": ["100ml", "150ml"], "colors": ["Standard"]},
        {"name": "Aloe Vera Gel 200ml",          "brand": "Wow",          "price": (249, 499),   "cost_ratio": (0.24, 0.34), "sizes": ["200ml", "300ml"], "colors": ["Standard"]},
        {"name": "Hair Oil — Bhringraj 200ml",   "brand": "Forest Essentials", "price": (599, 1499), "cost_ratio": (0.30, 0.40), "sizes": ["200ml"], "colors": ["Standard"]},
        {"name": "Compact Powder SPF 30",        "brand": "Maybelline",   "price": (399, 799),   "cost_ratio": (0.28, 0.38), "sizes": ["Standard"], "colors": ["Ivory", "Natural", "Sand", "Caramel"]},
        {"name": "Kajal — Waterproof",           "brand": "Colorbar",     "price": (249, 499),   "cost_ratio": (0.24, 0.34), "sizes": ["Standard"], "colors": ["Intense Black", "Brown"]},
        {"name": "Perfume EDP 100ml",            "brand": "Skinn by Titan","price": (1499, 2999), "cost_ratio": (0.32, 0.42), "sizes": ["50ml", "100ml"], "colors": ["Celeste", "Nude", "Raw", "Sheer"]},
        {"name": "Moisturiser SPF 15 100ml",     "brand": "Nivea",        "price": (299, 599),   "cost_ratio": (0.26, 0.36), "sizes": ["100ml", "200ml"], "colors": ["Standard"]},
        {"name": "Nail Polish Set (6 pcs)",      "brand": "Nykaa",        "price": (499, 999),   "cost_ratio": (0.28, 0.38), "sizes": ["Standard"], "colors": ["Nudes", "Brights", "Pastels", "Glitter"]},
    ],
    "Electronics": [
        {"name": "TWS Earbuds — ANC",           "brand": "boAt",         "price": (1999, 4999), "cost_ratio": (0.50, 0.60), "sizes": ["Standard"], "colors": ["Black", "White", "Blue"]},
        {"name": "Smartwatch — Fitness Pro",     "brand": "Noise",        "price": (2499, 5999), "cost_ratio": (0.48, 0.58), "sizes": ["Standard"], "colors": ["Black", "Silver", "Rose Gold"]},
        {"name": "10000 mAh Power Bank",        "brand": "Ambrane",      "price": (999, 1999),  "cost_ratio": (0.50, 0.60), "sizes": ["Standard"], "colors": ["Black", "White", "Blue"]},
        {"name": "Bluetooth Speaker Portable",   "brand": "JBL",          "price": (2499, 5999), "cost_ratio": (0.52, 0.62), "sizes": ["Standard"], "colors": ["Black", "Red", "Blue", "Camouflage"]},
        {"name": "USB-C Fast Charger 65W",       "brand": "Anker",        "price": (1499, 2999), "cost_ratio": (0.48, 0.58), "sizes": ["Standard"], "colors": ["White", "Black"]},
        {"name": "Wireless Mouse Ergonomic",     "brand": "Logitech",     "price": (999, 2499),  "cost_ratio": (0.48, 0.58), "sizes": ["Standard"], "colors": ["Black", "Grey", "White"]},
        {"name": "Tablet Stand Adjustable",      "brand": "AmazonBasics", "price": (599, 1299),  "cost_ratio": (0.44, 0.54), "sizes": ["Standard"], "colors": ["Silver", "Black"]},
        {"name": "LED Desk Lamp — Touch",        "brand": "Wipro",        "price": (1299, 2499), "cost_ratio": (0.46, 0.56), "sizes": ["Standard"], "colors": ["White", "Black"]},
        {"name": "Webcam HD 1080p",              "brand": "Zebronics",    "price": (1499, 3499), "cost_ratio": (0.50, 0.60), "sizes": ["Standard"], "colors": ["Black"]},
        {"name": "Smart Plug Wi-Fi (2-Pack)",    "brand": "Wipro Smart",  "price": (999, 1999),  "cost_ratio": (0.48, 0.58), "sizes": ["Standard"], "colors": ["White"]},
    ],
}

# Promotion templates
PROMOTION_TEMPLATES = [
    {"name": "Summer Sale",          "type": "seasonal",   "discount_range": (15, 35), "duration_days": 14},
    {"name": "Monsoon Madness",      "type": "seasonal",   "discount_range": (20, 40), "duration_days": 10},
    {"name": "Festive Dhamaka",      "type": "festival",   "discount_range": (20, 50), "duration_days": 7},
    {"name": "Republic Day Special", "type": "national",   "discount_range": (10, 30), "duration_days": 5},
    {"name": "Weekend Flash Sale",   "type": "flash",      "discount_range": (25, 45), "duration_days": 2},
    {"name": "Buy 2 Get 1 Free",     "type": "bundle",     "discount_range": (30, 33), "duration_days": 7},
    {"name": "New Arrival Launch",   "type": "launch",     "discount_range": (5, 15),  "duration_days": 10},
    {"name": "Clearance — End of Season", "type": "clearance", "discount_range": (40, 60), "duration_days": 21},
    {"name": "Diwali Mega Offer",    "type": "festival",   "discount_range": (25, 50), "duration_days": 10},
    {"name": "Back to School",       "type": "thematic",   "discount_range": (10, 25), "duration_days": 14},
]


# ═══════════════════════════════════════════════════════════════════════════
# Product Generation
# ═══════════════════════════════════════════════════════════════════════════

def _generate_sku(product_id: int, size: str, color: str) -> str:
    """Generate a deterministic SKU string like ``RB-MW-00101-M-BLU``."""
    color_code = color[:3].upper().replace(" ", "")
    size_code = size.replace("-", "").replace(" ", "")[:3].upper()
    return f"RB-{product_id:05d}-{size_code}-{color_code}"


@lru_cache(maxsize=1)
def get_dynamic_products() -> list[dict[str, Any]]:
    """Generate the full product catalogue with SKU variants.

    Returns a list of product dicts. Each product contains a ``variants``
    list of {sku, size, color} dicts plus aggregated product-level fields.
    """
    rng = _seeded_rng("products")
    products: list[dict[str, Any]] = []
    product_id = 1

    for category, items in CATEGORIES.items():
        for item in items:
            price_low, price_high = item["price"]
            base_price = round(rng.uniform(price_low, price_high), 0)
            # Round to nearest 9 for Indian retail pricing psychology
            base_price = math.ceil(base_price / 10) * 10 - 1  # e.g. 1299, 2499

            cost_lo, cost_hi = item["cost_ratio"]
            cost = round(base_price * rng.uniform(cost_lo, cost_hi), 2)
            margin = round((base_price - cost) / base_price * 100, 1)

            sell_through = round(rng.uniform(0.35, 0.92), 2)
            trend_score = round(rng.uniform(-1.0, 1.0), 2)
            promo_eligible = rng.random() < 0.6

            # Build SKU variants
            variants: list[dict[str, str]] = []
            for size in item["sizes"]:
                for color in item["colors"]:
                    sku = _generate_sku(product_id, size, color)
                    variants.append({
                        "sku": sku,
                        "size": size,
                        "color": color,
                        "variant_price": base_price,
                    })

            total_inventory = sum(
                rng.randint(5, 80) for _ in variants
            )

            product = {
                "id": product_id,
                "name": item["name"],
                "brand": item["brand"],
                "category": category,
                "subcategory": category,  # simplified; can be extended
                "base_price": base_price,
                "cost": cost,
                "margin_pct": margin,
                "inventory": total_inventory,
                "sell_through_rate": sell_through,
                "trend_score": trend_score,
                "promotion_eligible": promo_eligible,
                "image_ref": f"/static/products/{category.lower()}/{product_id:05d}.webp",
                "variants": variants,
                "variant_count": len(variants),
                "sku": variants[0]["sku"] if variants else "",
                "tenant_id": "default",
            }
            products.append(product)
            product_id += 1

    return products


# ═══════════════════════════════════════════════════════════════════════════
# Store Generation
# ═══════════════════════════════════════════════════════════════════════════

@lru_cache(maxsize=1)
def get_dynamic_stores() -> list[dict[str, Any]]:
    """Generate 50 stores across Indian cities and regions."""
    rng = _seeded_rng("stores")
    stores: list[dict[str, Any]] = []
    store_id = 1

    # Distribute 50 stores across cities. Larger cities get more.
    city_weights = {
        "Mumbai": 6, "Delhi": 5, "Bangalore": 5, "Pune": 4, "Chennai": 4,
        "Hyderabad": 4, "Kolkata": 3, "Ahmedabad": 3, "Jaipur": 3,
        "Lucknow": 2, "Surat": 2, "Kochi": 2, "Chandigarh": 2,
        "Bhubaneswar": 2, "Patna": 2, "Guwahati": 1,
    }

    # Map city -> region for fast lookup
    city_to_region: dict[str, str] = {}
    for region, cities in REGIONS.items():
        for city in cities:
            city_to_region[city] = region

    for city, count in city_weights.items():
        meta = CITY_META[city]
        for i in range(count):
            store_type = rng.choice(STORE_TYPES)
            locality_names = {
                "Mumbai": ["Andheri", "Bandra", "Powai", "Juhu", "Colaba", "Lower Parel"],
                "Delhi": ["Connaught Place", "Saket", "Vasant Kunj", "Karol Bagh", "Dwarka"],
                "Bangalore": ["Koramangala", "Indiranagar", "Whitefield", "MG Road", "Jayanagar"],
                "Pune": ["Koregaon Park", "FC Road", "Hinjewadi", "Viman Nagar"],
                "Chennai": ["T Nagar", "Anna Nagar", "Velachery", "Nungambakkam"],
                "Hyderabad": ["Banjara Hills", "Hitech City", "Jubilee Hills", "Ameerpet"],
                "Kolkata": ["Park Street", "Salt Lake", "New Market"],
                "Ahmedabad": ["SG Highway", "CG Road", "Prahlad Nagar"],
                "Jaipur": ["MI Road", "Vaishali Nagar", "Malviya Nagar"],
                "Lucknow": ["Hazratganj", "Gomti Nagar"],
                "Surat": ["Adajan", "Vesu"],
                "Kochi": ["MG Road Kochi", "Edappally"],
                "Chandigarh": ["Sector 17", "Sector 35"],
                "Bhubaneswar": ["Saheed Nagar", "Patia"],
                "Patna": ["Boring Road", "Fraser Road"],
                "Guwahati": ["GS Road"],
            }
            localities = locality_names.get(city, [city])
            locality = localities[i % len(localities)]

            store_name = f"Retail Brain {locality} ({store_type})"

            # Jitter lat/lng slightly for each store
            lat = meta["lat"] + rng.uniform(-0.05, 0.05)
            lng = meta["lng"] + rng.uniform(-0.05, 0.05)

            stores.append({
                "id": store_id,
                "name": store_name,
                "type": store_type,
                "city": city,
                "state": meta["state"],
                "country": "India",
                "region": city_to_region.get(city, "Unknown"),
                "lat": round(lat, 6),
                "lng": round(lng, 6),
                "locality": locality,
                "avg_footfall": rng.randint(200, 1200),
                "sqft": rng.choice([1200, 1800, 2500, 3500, 5000, 8000]),
                "tenant_id": "default",
            })
            store_id += 1

    return stores


# ═══════════════════════════════════════════════════════════════════════════
# Retail Hierarchy
# ═══════════════════════════════════════════════════════════════════════════

@lru_cache(maxsize=1)
def get_retail_hierarchy() -> dict[str, Any]:
    """Return the complete Organization -> Region -> Store -> Category -> Product tree."""
    stores = get_dynamic_stores()
    products = get_dynamic_products()

    # Group stores by region
    region_store_map: dict[str, list[dict]] = {}
    for store in stores:
        region_store_map.setdefault(store["region"], []).append(store)

    # Group products by category
    category_product_map: dict[str, list[dict]] = {}
    for product in products:
        category_product_map.setdefault(product["category"], []).append(product)

    # Build hierarchy
    hierarchy: dict[str, Any] = {
        "organization": ORGANIZATION,
        "regions": [],
    }

    for region_name, region_stores in region_store_map.items():
        region_node = {
            "name": region_name,
            "store_count": len(region_stores),
            "stores": [
                {
                    "id": s["id"],
                    "name": s["name"],
                    "city": s["city"],
                    "type": s["type"],
                }
                for s in region_stores
            ],
            "categories": [],
        }

        for cat_name, cat_products in category_product_map.items():
            category_node = {
                "name": cat_name,
                "product_count": len(cat_products),
                "products": [
                    {
                        "id": p["id"],
                        "name": p["name"],
                        "brand": p["brand"],
                        "sku_count": p["variant_count"],
                    }
                    for p in cat_products
                ],
            }
            region_node["categories"].append(category_node)

        hierarchy["regions"].append(region_node)

    return hierarchy


# ═══════════════════════════════════════════════════════════════════════════
# Weather Signals
# ═══════════════════════════════════════════════════════════════════════════

@lru_cache(maxsize=1)
def get_weather_signals() -> list[dict[str, Any]]:
    """Generate 90 days of daily weather data per city.

    Each record: {date, city, temperature_c, rain_probability,
                  weather_impact_score, condition}
    """
    rng = _seeded_rng("weather")
    today = datetime.now().date()
    start_date = today - timedelta(days=89)
    signals: list[dict[str, Any]] = []

    conditions_dry = ["Sunny", "Clear", "Partly Cloudy", "Hazy"]
    conditions_wet = ["Light Rain", "Heavy Rain", "Thunderstorm", "Overcast"]

    for city, meta in CITY_META.items():
        base_temp = meta["avg_temp"]
        monsoon_months = meta["monsoon"]

        for day_offset in range(90):
            current_date = start_date + timedelta(days=day_offset)
            month = current_date.month

            # Temperature: seasonal variation + daily noise
            seasonal_shift = 4 * math.sin(2 * math.pi * (month - 4) / 12)
            daily_noise = rng.gauss(0, 2.5)
            temp = round(base_temp + seasonal_shift + daily_noise, 1)
            temp = max(8.0, min(48.0, temp))  # clamp

            # Rain probability — much higher in monsoon months
            if month in monsoon_months:
                rain_prob = round(rng.uniform(0.40, 0.90), 2)
            else:
                rain_prob = round(rng.uniform(0.02, 0.25), 2)

            # Condition
            if rain_prob > 0.5:
                condition = rng.choice(conditions_wet)
            elif rain_prob > 0.3:
                condition = rng.choice(["Overcast", "Light Rain", "Partly Cloudy"])
            else:
                condition = rng.choice(conditions_dry)

            # Weather impact score: negative means weather hurts footfall
            # Rain hurts, extreme heat hurts, pleasant weather helps
            impact = 0.0
            if rain_prob > 0.5:
                impact -= rng.uniform(0.15, 0.40)
            if temp > 40:
                impact -= rng.uniform(0.10, 0.25)
            elif 22 <= temp <= 32:
                impact += rng.uniform(0.0, 0.15)
            impact = round(max(-1.0, min(1.0, impact + rng.gauss(0, 0.05))), 3)

            signals.append({
                "date": current_date.isoformat(),
                "city": city,
                "region": next(
                    (r for r, cities in REGIONS.items() if city in cities),
                    "Unknown"
                ),
                "temperature_c": temp,
                "rain_probability": rain_prob,
                "condition": condition,
                "weather_impact_score": impact,
            })

    return signals


# ═══════════════════════════════════════════════════════════════════════════
# Sales History
# ═══════════════════════════════════════════════════════════════════════════

@lru_cache(maxsize=1)
def get_sales_history() -> list[dict[str, Any]]:
    """Generate 90 days of daily sales data per product per store.

    Returns aggregated daily records (not per-SKU). Each record includes
    units_sold, revenue, discount_applied, footfall_estimate and is
    influenced by:
      - day of week (weekends spike)
      - seasonal/monthly trends
      - weather impact
      - random noise
    """
    rng = _seeded_rng("sales_history")
    products = get_dynamic_products()
    stores = get_dynamic_stores()
    weather_lookup = _build_weather_lookup()

    today = datetime.now().date()
    start_date = today - timedelta(days=89)

    sales: list[dict[str, Any]] = []

    # Pre-compute category base-demand multipliers
    category_demand = {
        "Menswear": 1.0,
        "Womenswear": 1.1,
        "Kids": 0.8,
        "Footwear": 0.9,
        "Accessories": 0.7,
        "Beauty": 1.2,
        "Electronics": 0.6,
    }

    # Month-based seasonality index (1=Jan .. 12=Dec)
    # Peak around Oct-Nov (festive) and slight bump in Jan (new year sales)
    monthly_seasonality = {
        1: 1.10, 2: 0.90, 3: 0.85, 4: 0.80, 5: 0.78,
        6: 0.82, 7: 0.75, 8: 0.78, 9: 0.95, 10: 1.20,
        11: 1.30, 12: 1.15,
    }

    # Use a subset of stores and products to keep data volume manageable
    # For full generation: every product in every store every day = 50*65*90 = 292,500 rows
    # We'll generate for all stores but sample products per store for realism
    # Each store carries ~60-80% of the catalogue
    for store in stores:
        store_rng = _seeded_rng(f"sales_store_{store['id']}")
        store_product_ids = set()
        for p in products:
            if store_rng.random() < 0.72:  # 72% catalogue coverage
                store_product_ids.add(p["id"])

        store_city = store["city"]
        store_footfall_base = store.get("avg_footfall", 500)

        for day_offset in range(90):
            current_date = start_date + timedelta(days=day_offset)
            day_of_week = current_date.weekday()  # 0=Mon .. 6=Sun
            month = current_date.month

            # Weekend multiplier
            if day_of_week == 5:  # Saturday
                weekend_mult = 1.35
            elif day_of_week == 6:  # Sunday
                weekend_mult = 1.50
            elif day_of_week == 4:  # Friday evening effect
                weekend_mult = 1.10
            else:
                weekend_mult = 1.0

            # Seasonal multiplier
            season_mult = monthly_seasonality.get(month, 1.0)

            # Weather impact
            weather = weather_lookup.get((store_city, current_date.isoformat()))
            weather_mult = 1.0
            if weather:
                weather_mult = 1.0 + weather["weather_impact_score"]

            # Footfall for the day
            day_footfall = int(
                store_footfall_base * weekend_mult * season_mult * weather_mult
                * rng.uniform(0.80, 1.20)
            )
            day_footfall = max(20, day_footfall)

            for product in products:
                if product["id"] not in store_product_ids:
                    continue

                cat = product["category"]
                cat_mult = category_demand.get(cat, 1.0)

                # Base units: derived from footfall and conversion
                conversion_rate = rng.uniform(0.01, 0.06) * cat_mult
                base_units = day_footfall * conversion_rate

                # Apply all multipliers + noise
                units_sold = max(0, int(
                    base_units
                    * weekend_mult
                    * season_mult
                    * weather_mult
                    * rng.uniform(0.5, 1.5)
                ))

                if units_sold == 0 and rng.random() < 0.3:
                    # 30% chance of at least 1 unit sold even on bad days
                    units_sold = 1

                # Revenue with possible discount
                discount_pct = 0.0
                if rng.random() < 0.15:  # 15% of transactions have a discount
                    discount_pct = round(rng.choice([5, 10, 15, 20, 25, 30]), 0)

                unit_price = product["base_price"] * (1 - discount_pct / 100)
                revenue = round(units_sold * unit_price, 2)

                sales.append({
                    "date": current_date.isoformat(),
                    "store_id": store["id"],
                    "store_name": store["name"],
                    "city": store_city,
                    "region": store["region"],
                    "product_id": product["id"],
                    "product_name": product["name"],
                    "category": cat,
                    "brand": product["brand"],
                    "units_sold": units_sold,
                    "unit_price": round(unit_price, 2),
                    "revenue": revenue,
                    "discount_pct": discount_pct,
                    "footfall": day_footfall,
                    "day_of_week": current_date.strftime("%A"),
                    "month": month,
                })

    return sales


def _build_weather_lookup() -> dict[tuple[str, str], dict[str, Any]]:
    """Build a {(city, date_iso) -> weather_record} lookup from signals."""
    signals = get_weather_signals()
    lookup: dict[tuple[str, str], dict[str, Any]] = {}
    for w in signals:
        lookup[(w["city"], w["date"])] = w
    return lookup


# ═══════════════════════════════════════════════════════════════════════════
# Inventory Movements
# ═══════════════════════════════════════════════════════════════════════════

@lru_cache(maxsize=1)
def get_inventory_movements() -> list[dict[str, Any]]:
    """Generate daily stock-in / stock-out per store.

    Stock-out is derived from sales. Stock-in (replenishment) happens
    on periodic intervals with some randomness to simulate real supply
    chain patterns.
    """
    rng = _seeded_rng("inventory")
    stores = get_dynamic_stores()
    products = get_dynamic_products()

    today = datetime.now().date()
    start_date = today - timedelta(days=89)

    # Build a quick sales lookup: (store_id, product_id, date) -> units_sold
    sales = get_sales_history()
    sales_lookup: dict[tuple[int, int, str], int] = {}
    store_product_pairs: set[tuple[int, int]] = set()
    for s in sales:
        key = (s["store_id"], s["product_id"], s["date"])
        sales_lookup[key] = sales_lookup.get(key, 0) + s["units_sold"]
        store_product_pairs.add((s["store_id"], s["product_id"]))

    movements: list[dict[str, Any]] = []

    for store_id, product_id in store_product_pairs:
        store = next((s for s in stores if s["id"] == store_id), None)
        product = next((p for p in products if p["id"] == product_id), None)
        if not store or not product:
            continue

        mv_rng = _seeded_rng(f"inv_{store_id}_{product_id}")

        # Initial stock level
        stock_level = mv_rng.randint(30, 150)

        # Replenishment cycle: every 5-10 days
        replenish_interval = mv_rng.randint(5, 10)
        replenish_qty_base = mv_rng.randint(20, 80)

        for day_offset in range(90):
            current_date = start_date + timedelta(days=day_offset)
            date_str = current_date.isoformat()

            # Stock out = units sold
            stock_out = sales_lookup.get((store_id, product_id, date_str), 0)

            # Stock in = replenishment on interval days
            stock_in = 0
            if day_offset > 0 and day_offset % replenish_interval == 0:
                # Replenishment with some variance
                stock_in = max(0, int(replenish_qty_base * mv_rng.uniform(0.7, 1.3)))

            # Emergency restock if critically low
            if stock_level < 10 and stock_in == 0:
                if mv_rng.random() < 0.5:
                    stock_in = mv_rng.randint(15, 40)

            stock_level = max(0, stock_level + stock_in - stock_out)

            movements.append({
                "date": date_str,
                "store_id": store_id,
                "store_name": store["name"],
                "product_id": product_id,
                "product_name": product["name"],
                "category": product["category"],
                "stock_in": stock_in,
                "stock_out": stock_out,
                "stock_level": stock_level,
                "city": store["city"],
                "region": store["region"],
            })

    return movements


# ═══════════════════════════════════════════════════════════════════════════
# Promotions
# ═══════════════════════════════════════════════════════════════════════════

@lru_cache(maxsize=1)
def get_dynamic_promotions() -> list[dict[str, Any]]:
    """Generate active and historical promotions with linked products.

    Creates ~20-30 promotions spanning the 90-day window. Each promotion
    targets 1-3 categories and applies to a random subset of products
    within those categories.
    """
    rng = _seeded_rng("promotions")
    products = get_dynamic_products()
    today = datetime.now().date()
    start_date = today - timedelta(days=89)

    # Group product IDs by category
    products_by_category: dict[str, list[int]] = {}
    for p in products:
        products_by_category.setdefault(p["category"], []).append(p["id"])

    all_categories = list(products_by_category.keys())
    promotions: list[dict[str, Any]] = []
    promo_id = 1

    # Distribute promotions across the 90-day window
    num_promotions = rng.randint(22, 30)

    for _ in range(num_promotions):
        template = rng.choice(PROMOTION_TEMPLATES)
        discount_pct = round(rng.uniform(*template["discount_range"]), 1)
        duration = template["duration_days"] + rng.randint(-2, 3)
        duration = max(1, duration)

        # Random start within the 90 days, allowing some to still be active
        promo_start_offset = rng.randint(0, 85)
        promo_start = start_date + timedelta(days=promo_start_offset)
        promo_end = promo_start + timedelta(days=duration)

        is_active = promo_start <= today <= promo_end
        status = "active" if is_active else ("upcoming" if promo_start > today else "expired")

        # Target 1-3 categories
        num_cats = rng.randint(1, 3)
        target_categories = rng.sample(all_categories, min(num_cats, len(all_categories)))

        # Select 30-70% of products from each targeted category
        affected_product_ids: list[int] = []
        for cat in target_categories:
            cat_pids = products_by_category[cat]
            sample_size = max(1, int(len(cat_pids) * rng.uniform(0.3, 0.7)))
            affected_product_ids.extend(rng.sample(cat_pids, sample_size))

        promo_name = template["name"]
        if status == "expired" and rng.random() < 0.3:
            promo_name += " (Extended)"

        promotions.append({
            "id": promo_id,
            "name": promo_name,
            "type": template["type"],
            "discount_pct": discount_pct,
            "start_date": promo_start.isoformat(),
            "end_date": promo_end.isoformat(),
            "status": status,
            "is_active": is_active,
            "target_categories": target_categories,
            "affected_product_ids": affected_product_ids,
            "affected_product_count": len(affected_product_ids),
            "estimated_revenue_impact_pct": round(rng.uniform(2.0, 18.0), 1),
            "tenant_id": "default",
        })
        promo_id += 1

    # Sort by start date
    promotions.sort(key=lambda p: p["start_date"])
    return promotions


# ═══════════════════════════════════════════════════════════════════════════
# Aggregate Accessors & Full Dataset
# ═══════════════════════════════════════════════════════════════════════════

@lru_cache(maxsize=1)
def generate_all() -> dict[str, Any]:
    """Generate and return the complete synthetic dataset.

    Returns a dictionary with keys:
        - organization
        - hierarchy
        - products
        - stores
        - sales_history
        - weather_signals
        - inventory_movements
        - promotions
        - metadata
    """
    products = get_dynamic_products()
    stores = get_dynamic_stores()
    sales = get_sales_history()
    weather = get_weather_signals()
    inventory = get_inventory_movements()
    promotions = get_dynamic_promotions()
    hierarchy = get_retail_hierarchy()

    today = datetime.now().date()

    return {
        "organization": ORGANIZATION,
        "hierarchy": hierarchy,
        "products": products,
        "stores": stores,
        "sales_history": sales,
        "weather_signals": weather,
        "inventory_movements": inventory,
        "promotions": promotions,
        "metadata": {
            "generated_at": datetime.now().isoformat(),
            "seed": 42,
            "date_range": {
                "start": (today - timedelta(days=89)).isoformat(),
                "end": today.isoformat(),
                "days": 90,
            },
            "counts": {
                "products": len(products),
                "variants": sum(p["variant_count"] for p in products),
                "stores": len(stores),
                "categories": len(CATEGORIES),
                "sales_records": len(sales),
                "weather_records": len(weather),
                "inventory_records": len(inventory),
                "promotions": len(promotions),
            },
        },
    }


# ═══════════════════════════════════════════════════════════════════════════
# Convenience Summaries
# ═══════════════════════════════════════════════════════════════════════════

def get_category_summary() -> list[dict[str, Any]]:
    """Aggregate product count, avg price, avg margin per category."""
    products = get_dynamic_products()
    cat_data: dict[str, list[dict]] = {}
    for p in products:
        cat_data.setdefault(p["category"], []).append(p)

    summaries = []
    for cat, prods in cat_data.items():
        avg_price = sum(p["base_price"] for p in prods) / len(prods)
        avg_margin = sum(p["margin_pct"] for p in prods) / len(prods)
        total_inventory = sum(p["inventory"] for p in prods)
        summaries.append({
            "category": cat,
            "product_count": len(prods),
            "avg_price": round(avg_price, 2),
            "avg_margin_pct": round(avg_margin, 1),
            "total_inventory": total_inventory,
        })
    return summaries


def get_store_performance_summary() -> list[dict[str, Any]]:
    """Aggregate total revenue, units, avg daily revenue per store."""
    sales = get_sales_history()
    store_data: dict[int, dict[str, Any]] = {}

    for s in sales:
        sid = s["store_id"]
        if sid not in store_data:
            store_data[sid] = {
                "store_id": sid,
                "store_name": s["store_name"],
                "city": s["city"],
                "region": s["region"],
                "total_revenue": 0.0,
                "total_units": 0,
                "days_active": set(),
            }
        store_data[sid]["total_revenue"] += s["revenue"]
        store_data[sid]["total_units"] += s["units_sold"]
        store_data[sid]["days_active"].add(s["date"])

    results = []
    for sid, data in store_data.items():
        days = len(data.pop("days_active"))
        data["days_active"] = days
        data["avg_daily_revenue"] = round(data["total_revenue"] / max(1, days), 2)
        data["total_revenue"] = round(data["total_revenue"], 2)
        results.append(data)

    results.sort(key=lambda x: x["total_revenue"], reverse=True)
    return results


def get_active_promotions() -> list[dict[str, Any]]:
    """Return only currently active promotions."""
    return [p for p in get_dynamic_promotions() if p["is_active"]]


def get_sales_by_date_range(
    start_date: str | None = None,
    end_date: str | None = None,
    store_id: int | None = None,
    category: str | None = None,
) -> list[dict[str, Any]]:
    """Filter sales history by date range, store, or category."""
    sales = get_sales_history()
    filtered = sales

    if start_date:
        filtered = [s for s in filtered if s["date"] >= start_date]
    if end_date:
        filtered = [s for s in filtered if s["date"] <= end_date]
    if store_id is not None:
        filtered = [s for s in filtered if s["store_id"] == store_id]
    if category:
        filtered = [s for s in filtered if s["category"].lower() == category.lower()]

    return filtered


def get_weather_for_city(city: str) -> list[dict[str, Any]]:
    """Return weather signals for a specific city."""
    return [w for w in get_weather_signals() if w["city"] == city]


def get_inventory_for_store(store_id: int) -> list[dict[str, Any]]:
    """Return inventory movements for a specific store."""
    return [m for m in get_inventory_movements() if m["store_id"] == store_id]

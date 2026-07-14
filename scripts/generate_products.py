"""
Generates data/products.json: a small, hand-designed sample catalog
(around 15 items per category, ~75 total) covering the categories
requested -- phones, earbuds, t-shirts, bags, cables.

This is intentionally NOT pulled from any external API or database --
per the requirement to keep the dataset small and avoid a real backend,
everything here is deterministic sample data defined directly in this
script.

Usage:
    python scripts/generate_products.py
"""

import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.config import PRODUCTS_FILE

# ---------------------------------------------------------------------------
# Each category template lists (brand, model, price, *extra_spec_values).
# Keeping the raw data as short tuples (rather than one dict literal per
# product) is what keeps this file readable at ~75 products instead of
# sprawling across many hundreds of lines.
# ---------------------------------------------------------------------------

PHONES = [
    # brand, model, price, ram_gb, storage_gb, battery_mah, camera_mp
    ("Vivo", "V30 5G", 32999, 8, 128, 5000, 50),
    ("Vivo", "Y200e 5G", 18999, 8, 128, 5000, 50),
    ("Vivo", "X100", 59999, 12, 256, 5400, 50),
    ("Samsung", "Galaxy S24", 74999, 8, 256, 4000, 50),
    ("Samsung", "Galaxy A55", 39999, 8, 128, 5000, 50),
    ("Samsung", "Galaxy M34", 17999, 6, 128, 6000, 50),
    ("Apple", "iPhone 15", 79999, 6, 128, 3349, 48),
    ("Apple", "iPhone 15 Pro", 134900, 8, 256, 3274, 48),
    ("OnePlus", "12R", 45999, 8, 128, 5500, 50),
    ("OnePlus", "Nord CE 4", 24999, 8, 128, 5500, 50),
    ("Xiaomi", "14 Civi", 39999, 8, 256, 4700, 50),
    ("Xiaomi", "Redmi Note 13 Pro", 25999, 8, 128, 5100, 200),
    ("Realme", "12 Pro+", 29999, 8, 128, 5000, 50),
    ("Realme", "Narzo 70 Pro", 21999, 8, 128, 5000, 100),
    ("Google", "Pixel 8", 75999, 8, 128, 4575, 50),
]

EARBUDS = [
    # brand, model, price, battery_hours, bt_version, water_resistant
    ("boAt", "Airdopes 141", 1299, 42, "5.3", True),
    ("boAt", "Airdopes 383", 1799, 32, "5.3", True),
    ("JBL", "Tune 230NC", 3499, 40, "5.3", True),
    ("JBL", "Wave Buds", 2299, 30, "5.3", True),
    ("Sony", "WF-C700N", 8990, 20, "5.2", True),
    ("Sony", "WF-1000XM5", 24990, 24, "5.3", True),
    ("OnePlus", "Buds 3", 5999, 44, "5.3", True),
    ("OnePlus", "Nord Buds 3", 2299, 38, "5.3", True),
    ("Realme", "Buds T310", 1999, 40, "5.3", True),
    ("Noise", "Buds VS104", 1299, 45, "5.3", True),
    ("Noise", "Buds Aer", 2499, 40, "5.3", True),
    ("Apple", "AirPods 4", 12900, 30, "5.3", False),
    ("Apple", "AirPods Pro 2", 24900, 30, "5.3", True),
    ("Samsung", "Galaxy Buds FE", 5999, 30, "5.3", True),
    ("Skullcandy", "Dime 3", 2999, 22, "5.3", True),
]

TSHIRTS = [
    # brand, model, price, sizes, color, fit
    ("Nike", "Dri-FIT Round Neck", 1495, "S,M,L,XL,XXL", "Black", "Regular"),
    ("Nike", "Sportswear Tee", 1795, "S,M,L,XL", "White", "Regular"),
    ("Adidas", "Essentials Tee", 1299, "S,M,L,XL,XXL", "Navy", "Regular"),
    ("Adidas", "Originals Trefoil Tee", 1599, "S,M,L,XL", "Grey Melange", "Regular"),
    ("Puma", "Essential Logo Tee", 999, "S,M,L,XL,XXL", "Black", "Regular"),
    ("Puma", "Active Tee", 899, "S,M,L,XL", "Red", "Slim"),
    ("H&M", "Regular Fit Cotton Tee", 599, "S,M,L,XL", "White", "Regular"),
    ("H&M", "Slim Fit Tee", 649, "S,M,L", "Beige", "Slim"),
    ("Levis", "Graphic Crew Tee", 1199, "S,M,L,XL,XXL", "Blue", "Regular"),
    ("Levis", "Classic Fit Tee", 1099, "S,M,L,XL", "Olive", "Regular"),
    ("Roadster", "Solid Round Neck Tee", 499, "S,M,L,XL,XXL", "Maroon", "Regular"),
    ("Roadster", "Printed Tee", 549, "S,M,L,XL", "Black", "Slim"),
    ("UrbanFit", "Cotton Basic Tee", 449, "S,M,L,XL,XXL", "Navy Blue", "Regular"),
    ("Van Heusen", "Polo Tee", 1399, "S,M,L,XL", "White", "Slim"),
    ("US Polo", "Half Sleeve Polo", 1599, "S,M,L,XL,XXL", "Green", "Regular"),
]

BAGS = [
    # brand, model, price, type, capacity_litres, material
    ("Wildcraft", "Wolf 30L Backpack", 1799, "Backpack", 30, "Polyester"),
    ("Wildcraft", "Voyager Duffel", 2499, "Duffel", 45, "Polyester"),
    ("American Tourister", "Airo Backpack", 1599, "Backpack", 32, "Polyester"),
    ("American Tourister", "Zing Sling Bag", 899, "Sling", 5, "Polyester"),
    ("Skybags", "Footloose Backpack", 1299, "Backpack", 28, "Nylon"),
    ("Skybags", "Helix Trolley", 4499, "Trolley", 65, "Polycarbonate"),
    ("Puma", "Deck Backpack", 1699, "Backpack", 25, "Polyester"),
    ("Nike", "Brasilia Backpack", 2199, "Backpack", 24, "Polyester"),
    ("Adidas", "Classic Backpack", 1999, "Backpack", 26, "Polyester"),
    ("Fastrack", "Urban Sling", 799, "Sling", 4, "PU Leather"),
    ("HP", "15.6 inch Laptop Backpack", 1499, "Laptop Backpack", 22, "Polyester"),
    ("Dell", "Essential Backpack", 1899, "Laptop Backpack", 20, "Polyester"),
    ("Lavie", "Women's Tote Bag", 1299, "Tote", 12, "PU Leather"),
    ("Caprese", "Sling Handbag", 1499, "Sling", 6, "PU Leather"),
    ("TrailPack", "Travel Backpack", 2299, "Backpack", 40, "Ripstop Nylon"),
]

CABLES = [
    # brand, model, price, connector_type, length_m, fast_charging
    ("Anker", "PowerLine III USB-C", 799, "USB-C", 1.8, True),
    ("Anker", "PowerLine Lightning", 999, "Lightning", 0.9, True),
    ("boAt", "Deuce USB-C", 399, "USB-C", 1.5, True),
    ("boAt", "Micro USB Cable", 249, "Micro-USB", 1.5, True),
    ("Portronics", "Konnect Spydr USB-C", 349, "USB-C", 1.0, True),
    ("Ambrane", "60W Fast Charging Cable", 299, "USB-C", 1.0, True),
    ("Ambrane", "Lightning Cable", 449, "Lightning", 1.0, True),
    ("Realme", "SuperDart Charge Cable", 349, "USB-C", 1.0, True),
    ("Samsung", "25W USB-C Cable", 599, "USB-C", 1.0, True),
    ("Apple", "USB-C Charge Cable", 1900, "USB-C", 1.0, True),
    ("Mi", "Braided USB-C Cable", 299, "USB-C", 1.0, True),
    ("Syska", "Micro USB Cable", 199, "Micro-USB", 1.0, False),
    ("Zebronics", "USB-C to USB-C Cable", 249, "USB-C", 1.0, True),
    ("FastCharge", "USB-C Cable", 349, "USB-C", 1.2, True),
    ("Croma", "Lightning to USB Cable", 599, "Lightning", 1.0, True),
]

CATEGORY_IMAGE_KEYWORDS = {
    "Mobile Phones": "smartphone",
    "Bluetooth Earbuds": "earbuds",
    "T-Shirts": "tshirt",
    "Bags": "backpack",
    "Cables & Chargers": "usb-cable",
}


def build_image_url(category: str, product_id: int) -> str:
    """Builds a LoremFlickr URL: real photo, filtered by category keyword."""
    keyword = CATEGORY_IMAGE_KEYWORDS[category]
    return f"https://loremflickr.com/400/400/{keyword}?lock={product_id}"


CATEGORY_BUILDERS = {
    "Mobile Phones": (
        PHONES,
        lambda row: {
            "ram_gb": row[3],
            "storage_gb": row[4],
            "battery_mah": row[5],
            "camera_mp": row[6],
        },
    ),
    "Bluetooth Earbuds": (
        EARBUDS,
        lambda row: {
            "battery_hours": row[3],
            "bluetooth_version": row[4],
            "water_resistant": row[5],
        },
    ),
    "T-Shirts": (
        TSHIRTS,
        lambda row: {
            "sizes_available": row[3].split(","),
            "color": row[4],
            "fit": row[5],
        },
    ),
    "Bags": (
        BAGS,
        lambda row: {
            "bag_type": row[3],
            "capacity_litres": row[4],
            "material": row[5],
        },
    ),
    "Cables & Chargers": (
        CABLES,
        lambda row: {
            "connector_type": row[3],
            "length_m": row[4],
            "fast_charging": row[5],
        },
    ),
}


def build_catalog() -> list[dict]:
    """Flattens every category's rows into a single list of product dicts."""
    products = []
    product_id = 1
    for category, (rows, spec_builder) in CATEGORY_BUILDERS.items():
        for row in rows:
            brand, model, price = row[0], row[1], row[2]
            products.append(
                {
                    "product_id": f"P{product_id:04d}",
                    "name": f"{brand} {model}",
                    "brand": brand,
                    "category": category,
                    "price": price,
                    "rating": round(3.6 + (product_id % 5) * 0.28, 1),  # deterministic 3.6-4.7
                    "image_url": build_image_url(category, product_id),
                    "specs": spec_builder(row),
                }
            )
            product_id += 1
    return products


def main() -> None:
    catalog = build_catalog()
    PRODUCTS_FILE.write_text(json.dumps(catalog, indent=2), encoding="utf-8")
    print(f"Wrote {len(catalog)} products to {PRODUCTS_FILE}")


if __name__ == "__main__":
    main()

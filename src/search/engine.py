"""
Search and filtering logic for the product catalog.

Everything here operates on the in-memory list of ~75 products, so a
single linear pass (O(n)) per filter step is more than fast enough --
there is no need for an external search index at this data size. Sorting
uses Python's Timsort, which is O(n log n).
"""

from typing import Optional


def _matches_query(product: dict, query: str) -> bool:
    """Case-insensitive substring match against name, brand, and category.

    This is what powers "show me vivo phones" or "show me all t-shirts"
    style search-bar queries: the query just needs to appear in one of
    these three fields.
    """
    haystack = f"{product['name']} {product['brand']} {product['category']}".lower()
    return query.lower().strip() in haystack


def search_products(
    products: list[dict],
    query: str = "",
    category: Optional[str] = None,
    brand: Optional[str] = None,
    sort_by: str = "relevance",
) -> list[dict]:
    """Filters and sorts the catalog based on search bar text + dropdowns.

    Args:
        products: full catalog (or a pre-filtered subset).
        query: free-text search bar input, matched against name/brand/category.
        category: exact category filter, e.g. "Mobile Phones". None = all.
        brand: exact brand filter, e.g. "Vivo". None = all.
        sort_by: "relevance" (catalog order), "price_low", "price_high", "rating".
    """
    results = products

    if category:
        results = [p for p in results if p["category"] == category]

    if brand:
        results = [p for p in results if p["brand"] == brand]

    if query:
        results = [p for p in results if _matches_query(p, query)]

    if sort_by == "price_low":
        results = sorted(results, key=lambda p: p["price"])
    elif sort_by == "price_high":
        results = sorted(results, key=lambda p: p["price"], reverse=True)
    elif sort_by == "rating":
        results = sorted(results, key=lambda p: p["rating"], reverse=True)
    # "relevance" keeps the original catalog order as-is.

    return results


def get_categories(products: list[dict]) -> list[str]:
    """Returns all distinct categories, in a stable, human-friendly order."""
    seen = []
    for p in products:
        if p["category"] not in seen:
            seen.append(p["category"])
    return seen


def get_brands(products: list[dict], category: Optional[str] = None) -> list[str]:
    """Returns distinct brands, optionally scoped to one category.

    Scoping to category is what makes the brand dropdown only show
    relevant options (e.g. picking "T-Shirts" shows Nike/Adidas/Puma,
    not Anker/boAt from the cables category).
    """
    scoped = [p for p in products if category is None or p["category"] == category]
    seen = []
    for p in scoped:
        if p["brand"] not in seen:
            seen.append(p["brand"])
    return sorted(seen)

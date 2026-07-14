"""
Loads the product catalog from data/products.json.

Kept as a single small function (not a class) since there's no state to
manage here -- just a JSON file read. Cached at the Streamlit layer
(see app/streamlit_app.py) so the file is only read once per server
process, not on every user interaction.
"""

import json

from src.config import PRODUCTS_FILE


def load_products() -> list[dict]:
    """Reads and returns the full product catalog as a list of dicts."""
    if not PRODUCTS_FILE.exists():
        raise FileNotFoundError(
            f"{PRODUCTS_FILE} not found. Run "
            "`python scripts/generate_products.py` first."
        )
    return json.loads(PRODUCTS_FILE.read_text(encoding="utf-8"))

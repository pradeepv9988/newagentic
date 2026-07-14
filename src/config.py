"""
Central configuration for the Shopping Search UI project.

Same principle as the complaint-chatbot project: every path is derived
from this file's own location (not the current working directory), so
`streamlit run app/streamlit_app.py` behaves identically no matter which
folder you launch it from.
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"
PRODUCTS_FILE = DATA_DIR / "products.json"

ASSETS_DIR = PROJECT_ROOT / "assets"
IMAGES_DIR = ASSETS_DIR / "images"

# Make sure these exist even on a fresh clone.
for _d in (DATA_DIR, IMAGES_DIR):
    _d.mkdir(parents=True, exist_ok=True)

# Products shown per page in the results grid.
PAGE_SIZE = 12
GRID_COLUMNS = 3

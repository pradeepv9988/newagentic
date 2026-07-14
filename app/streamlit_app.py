"""
Streamlit front-end for the Shopping Search UI.

Flow:
    1. Demo login screen (see src/auth/users.py)
    2. Once logged in: a Flipkart/Ajio-style search + browse experience --
       search bar, category tabs, brand filter, product grid with photos.

Run with:
    streamlit run app/streamlit_app.py
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import streamlit as st

from src.auth.users import check_credentials
from src.config import GRID_COLUMNS
from src.data.loader import load_products
from src.search.engine import get_brands, get_categories, search_products

st.set_page_config(page_title="ShopEasy", page_icon="🛍️", layout="wide")


@st.cache_resource(show_spinner=False)
def get_catalog() -> list[dict]:
    """Cached so the ~75-product JSON file is read once per server
    process, not on every search keystroke or filter change."""
    return load_products()


def render_login() -> None:
    st.title("🛍️ ShopEasy")
    st.caption("Demo login — not real authentication. See src/auth/users.py")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log in")

    if submitted:
        if check_credentials(username, password):
            st.session_state.logged_in = True
            st.session_state.username = username
            st.rerun()
        else:
            st.error("Invalid username or password. Try demo / demo123.")

    st.info("Demo accounts: **admin/admin123**, **shopper/shopper123**, **demo/demo123**")


def _format_specs(product: dict) -> str:
    """Turns a product's specs dict into a short readable line, e.g.
    'RAM: 8GB · Storage: 128GB · Battery: 5000mAh'. Field names are
    prettified from snake_case for display."""
    pretty = {
        "ram_gb": ("RAM", "GB"),
        "storage_gb": ("Storage", "GB"),
        "battery_mah": ("Battery", "mAh"),
        "camera_mp": ("Camera", "MP"),
        "battery_hours": ("Battery Life", "hrs"),
        "bluetooth_version": ("Bluetooth", ""),
        "water_resistant": ("Water Resistant", ""),
        "sizes_available": ("Sizes", ""),
        "color": ("Color", ""),
        "fit": ("Fit", ""),
        "bag_type": ("Type", ""),
        "capacity_litres": ("Capacity", "L"),
        "material": ("Material", ""),
        "connector_type": ("Connector", ""),
        "length_m": ("Length", "m"),
        "fast_charging": ("Fast Charging", ""),
    }
    parts = []
    for key, value in product["specs"].items():
        label, unit = pretty.get(key, (key.replace("_", " ").title(), ""))
        if isinstance(value, list):
            value = ", ".join(value)
        elif isinstance(value, bool):
            value = "Yes" if value else "No"
        parts.append(f"{label}: {value}{unit}")
    return " · ".join(parts)


def render_product_card(product: dict) -> None:
    """Renders a single product tile: photo, name, brand, specs, price."""
    st.image(product["image_url"], use_container_width=True)
    st.markdown(f"**{product['name']}**")
    st.caption(product["brand"])
    st.caption(_format_specs(product))
    st.markdown(f"### ₹{product['price']:,}")
    st.caption(f"⭐ {product['rating']} / 5")


def render_shop() -> None:
    st.title("🛍️ ShopEasy")

    top_left, top_right = st.columns([5, 1])
    with top_left:
        st.caption(f"Logged in as **{st.session_state.username}**")
    with top_right:
        if st.button("Log out"):
            st.session_state.logged_in = False
            st.rerun()

    catalog = get_catalog()

    # --- Search bar (mandatory, per requirements) ---------------------------
    query = st.text_input(
        "🔍 Search",
        placeholder="Search e.g. 'vivo', 'earbuds', 'tshirt', 'backpack', 'cable'...",
        label_visibility="collapsed",
    )

    # --- Filters: category, brand, sort --------------------------------------
    filter_cols = st.columns([2, 2, 2])
    with filter_cols[0]:
        category_options = ["All Categories"] + get_categories(catalog)
        category = st.selectbox("Category", category_options)
        category = None if category == "All Categories" else category

    with filter_cols[1]:
        brand_options = ["All Brands"] + get_brands(catalog, category)
        brand = st.selectbox("Brand", brand_options)
        brand = None if brand == "All Brands" else brand

    with filter_cols[2]:
        sort_label_to_value = {
            "Relevance": "relevance",
            "Price: Low to High": "price_low",
            "Price: High to Low": "price_high",
            "Rating": "rating",
        }
        sort_label = st.selectbox("Sort by", list(sort_label_to_value.keys()))
        sort_by = sort_label_to_value[sort_label]

    results = search_products(catalog, query=query, category=category, brand=brand, sort_by=sort_by)

    st.markdown(f"**{len(results)} result{'s' if len(results) != 1 else ''} found**")
    st.divider()

    if not results:
        st.warning("No products matched your search. Try a different keyword or clear a filter.")
        return

    # --- Product grid ---------------------------------------------------------
    for row_start in range(0, len(results), GRID_COLUMNS):
        row_products = results[row_start : row_start + GRID_COLUMNS]
        cols = st.columns(GRID_COLUMNS)
        for col, product in zip(cols, row_products):
            with col:
                with st.container(border=True):
                    render_product_card(product)


def main() -> None:
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if st.session_state.logged_in:
        render_shop()
    else:
        render_login()


if __name__ == "__main__":
    main()

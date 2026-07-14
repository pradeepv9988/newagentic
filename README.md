# ShopEasy — Flipkart/Ajio-style Shopping Search UI

A lightweight, no-database product search & browse demo covering 5
categories (mobile phones, Bluetooth earbuds, t-shirts, bags, cables &
chargers), behind a simple demo login, built with Streamlit.

## 1. Pseudo-code overview

```
STEP 1 - CATALOG (no database)
  1.1 Define ~15 sample products per category as short data tuples
      (scripts/generate_products.py)
  1.2 Flatten into data/products.json (75 products total)

STEP 2 - IMAGES (mandatory photo per product, fully offline)
  2.1 Generate a simple color-coded placeholder card per product with
      Pillow (brand + name + category) -- no internet dependency, no
      product is ever missing a photo (scripts/generate_product_images.py)

STEP 3 - SEARCH & FILTER ENGINE (src/search/engine.py)
  3.1 Free-text search bar matches against name / brand / category
  3.2 Category dropdown filters to one category (or All)
  3.3 Brand dropdown, scoped to the selected category
  3.4 Sort by relevance / price / rating

STEP 4 - UI (app/streamlit_app.py)
  4.1 Demo login screen (src/auth/users.py) gates access
  4.2 Search bar + category/brand/sort filters
  4.3 Responsive product grid: photo, name, brand, key specs, price, rating
```

## 2. Folder structure

```
shopping-search-ui/
├── app/
│   └── streamlit_app.py        # Login screen + search/browse UI
├── assets/
│   └── images/                 # Generated placeholder product photos
├── data/
│   └── products.json           # Sample catalog (75 products, 5 categories)
├── scripts/
│   ├── generate_products.py       # Builds data/products.json
│   └── generate_product_images.py # Builds assets/images/*.png
├── src/
│   ├── config.py                # All paths & tunables in one place
│   ├── auth/users.py            # DEMO-ONLY login (no real security)
│   ├── data/loader.py           # Reads products.json
│   └── search/engine.py         # Search, filter, sort logic
├── requirements.txt
└── README.md
```

## 3. Setup

```bash
cd shopping-search-ui
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

The catalog (`data/products.json`) and all 75 product images are already
included, so you can skip straight to step 4. Only re-run the generator
scripts if you want to change the sample data:

```bash
python scripts/generate_products.py         # rebuilds data/products.json
python scripts/generate_product_images.py   # rebuilds assets/images/*.png
```

## 4. Run the app

```bash
streamlit run app/streamlit_app.py
```

Demo login accounts (see `src/auth/users.py`):

| Username | Password    |
|----------|-------------|
| admin    | admin123    |
| shopper  | shopper123  |
| demo     | demo123     |

Try:
- Typing "vivo" in the search bar → all Vivo phones
- Typing "tshirt" or picking **T-Shirts** from the category dropdown → all t-shirt brands
- Typing "earbuds" or picking **Bluetooth Earbuds** → all earbud brands
- Picking a category, then narrowing further with the **Brand** dropdown
- Sorting by **Price: Low to High** or **Rating**

## 5. Design notes / why things are built this way

- **No database, as requested**: the catalog is a static JSON file
  generated once by a script — there's no SQL, no ORM, no server-side
  storage to manage.
- **Small dataset on purpose**: 75 products total (15 per category) keeps
  the app light and fast, in line with the token/size constraints you
  mentioned — easy to extend by adding more rows to
  `scripts/generate_products.py` if you want more variety later.
- **Every product always has a photo**: images are generated locally with
  Pillow rather than linked from an external URL, so there's no risk of a
  broken image if a third-party host is down or offline.
- **No path issues at runtime**: every path in `src/config.py` is derived
  from the file's own location, so `streamlit run app/streamlit_app.py`
  works the same regardless of your current working directory.
- **Category-scoped brand filter**: picking "T-Shirts" only shows
  clothing brands in the Brand dropdown (not phone or cable brands),
  mirroring how real marketplace apps narrow filters contextually.
- **This is a demo**: the login has no real security and the "photos" are
  generated placeholder cards, not real product photography. Swap
  `src/auth/users.py` for real authentication and `data/products.json`
  for a real product feed to move this toward production.

## 6. Extending this project

- Add more products: extend the row lists in `scripts/generate_products.py`
  and re-run the generator script.
- Add more categories: add a new template list + entry in
  `CATEGORY_BUILDERS`, plus a keyword in `CATEGORY_IMAGE_KEYWORDS`
  (`scripts/generate_products.py`).
- Swap placeholder images for real photos: replace the URLs in
  `data/products.json` (`image_url` field) with your own image URLs.

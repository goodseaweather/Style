from pathlib import Path

APP_NAME = "Outfit Presentation Generator"
APP_VERSION = "1.0.0"
DEFAULT_OUTPUT_FOLDER = Path("generated_outputs")

CATEGORY_DIRS = {
    "Tops": "Tops",
    "Blouses": "Blouses",
    "Shirts": "Shirts",
    "Sweaters": "Sweaters",
    "Blazers": "Blazers",
    "Coats": "Coats",
    "Dresses": "Dresses",
    "Skirts": "Skirts",
    "Pants": "Pants",
    "Jeans": "Jeans",
    "Shorts": "Shorts",
    "Leggings": "Leggings",
    "Tights": "Tights",
    "Shoes": "Shoes",
    "Bags": "Bags",
    "Accessories": "Accessories",
}

TOP_LIKE_CATEGORIES = ("Tops", "Blouses", "Shirts", "Sweaters")
BOTTOM_CATEGORIES = ("Skirts", "Pants", "Jeans", "Shorts", "Leggings")
DRESS_CATEGORIES = ("Dresses",)
OUTERWEAR_CATEGORIES = ("Blazers", "Coats")
SHOE_CATEGORIES = ("Shoes",)
BAG_CATEGORIES = ("Bags",)
ACCESSORY_CATEGORIES = ("Accessories",)

CATEGORY_LAYOUT_COORDINATES = {
    "Tops": (0.10, 0.16, 0.35, 0.40),
    "Blouses": (0.10, 0.16, 0.35, 0.40),
    "Shirts": (0.10, 0.16, 0.35, 0.40),
    "Sweaters": (0.10, 0.16, 0.35, 0.40),
    "Blazers": (0.08, 0.10, 0.38, 0.45),
    "Coats": (0.06, 0.08, 0.42, 0.50),
    "Dresses": (0.18, 0.10, 0.34, 0.72),
    "Skirts": (0.14, 0.20, 0.34, 0.42),
    "Pants": (0.14, 0.24, 0.34, 0.44),
    "Jeans": (0.14, 0.24, 0.34, 0.44),
    "Shorts": (0.14, 0.26, 0.34, 0.28),
    "Leggings": (0.14, 0.24, 0.34, 0.44),
    "Tights": (0.16, 0.26, 0.32, 0.26),
    "Shoes": (0.24, 0.78, 0.20, 0.12),
    "Bags": (0.72, 0.18, 0.16, 0.16),
    "Accessories": (0.20, 0.08, 0.12, 0.12),
}

PRESENTATION_SIZES = {
    "A4 Landscape": (1684, 1191),
    "A4 Portrait": (1191, 1684),
    "16:9": (1920, 1080),
    "4:3": (1600, 1200),
}

DEFAULT_TEMPLATE_DEFINITIONS = {
    "Luxury": {"slots": 1, "mode": "single"},
    "Classic": {"slots": 2, "mode": "split"},
    "Catalog": {"slots": 4, "mode": "grid"},
    "Grid": {"slots": 6, "mode": "grid"},
}

DEFAULT_SLOT_COORDINATES = {
    1: [(0.05, 0.06, 0.90, 0.88)],
    2: [(0.04, 0.06, 0.44, 0.86), (0.52, 0.06, 0.44, 0.86)],
    4: [
        (0.03, 0.06, 0.44, 0.40),
        (0.51, 0.06, 0.44, 0.40),
        (0.03, 0.50, 0.44, 0.40),
        (0.51, 0.50, 0.44, 0.40),
    ],
    6: [
        (0.02, 0.04, 0.30, 0.28),
        (0.34, 0.04, 0.30, 0.28),
        (0.66, 0.04, 0.30, 0.28),
        (0.02, 0.36, 0.30, 0.28),
        (0.34, 0.36, 0.30, 0.28),
        (0.66, 0.36, 0.30, 0.28),
    ],
}

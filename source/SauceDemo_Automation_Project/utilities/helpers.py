"""Reusable helper functions shared by page objects, tests and conftest."""
import os
import re
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP


def parse_price(text):
    """Extract a money value from text such as '$29.99' or 'Item total: $39.98'."""
    match = re.search(r"\$?(\d+(?:\.\d{1,2})?)", text.replace(",", ""))
    if not match:
        raise ValueError(f"No price found in text: {text!r}")
    return float(match.group(1))


def round_money(value):
    """Round to 2 decimals the way a cash register does (half-up, not banker's)."""
    return float(Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def product_slug(product_name):
    """Convert a product name to the slug SauceDemo uses in button IDs.

    'Sauce Labs Bike Light' -> 'sauce-labs-bike-light'
    """
    return product_name.lower().replace(" ", "-")


def safe_filename(text):
    """Turn any pytest node id into a safe file name."""
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", text).strip("_")[:150]


def unique_screenshot_path(folder, test_name):
    """Build a screenshot path that is unique even under parallel (xdist) runs.

    Uniqueness comes from: test name + xdist worker id + microsecond timestamp.
    """
    os.makedirs(folder, exist_ok=True)
    worker = os.getenv("PYTEST_XDIST_WORKER", "main")
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    return os.path.join(folder, f"{safe_filename(test_name)}_{worker}_{stamp}.png")

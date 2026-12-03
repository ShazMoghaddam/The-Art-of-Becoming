"""Render the README banner and the GitHub social preview from banner.html.

Usage (from the repo root):
    pip install playwright && playwright install chromium
    python3 assets/source/render.py

Outputs:
    assets/banner.png          2560 x 1280 (2x, sharp on high-density screens)
    assets/social-preview.png  1280 x 640  (GitHub's recommended size, kept under 1 MB)
"""

from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent
JOBS = [
    ("banner", "banner.png", 2),
    ("social", "social-preview.png", 1),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for element_id, filename, scale in JOBS:
        page = browser.new_page(device_scale_factor=scale, viewport={"width": 1400, "height": 800})
        page.goto((HERE / "banner.html").as_uri())
        page.wait_for_load_state("networkidle")
        page.locator(f"#{element_id}").screenshot(path=str(ASSETS / filename))
        page.close()
        print(f"Saved assets/{filename}")
    browser.close()

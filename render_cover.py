# -*- coding: utf-8 -*-
"""用 Playwright 把 cover.html 截成 1200x630 的 cover.jpg(網頁分享縮圖)。"""
import pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto((here / "cover.html").as_uri())
    pg.wait_for_load_state("networkidle")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(800)
    pg.screenshot(path=str(here / "cover.jpg"), type="jpeg", quality=90)
    b.close()
print("OK cover.jpg")

# -*- coding: utf-8 -*-
"""截一張乾淨的店外水餃屋畫面(隱藏所有 UI)給縮圖用。"""
import pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent
src = here.parent / "葉媽媽3D小店" / "index.html"
with sync_playwright() as p:
    b = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1500, "height": 900}, device_scale_factor=1.5)
    pg.goto(src.as_uri())
    pg.wait_for_function("!document.getElementById('loading') || getComputedStyle(document.getElementById('loading')).opacity==='0' || document.getElementById('loading').style.display==='none'", timeout=120000)
    pg.add_style_tag(content="#entrance,.topbar,.side,.hint,.dock,#talk,#loading,#veil{display:none!important}")
    pg.wait_for_timeout(1500)
    pg.evaluate("exLastDragT=1e9; exteriorCam.pos.set(0,14.5,EXT.z+36); exteriorCam.tgt.set(0,6.4,EXT.z+1); scene.userData.orbit.forEach(d=>d.scale.setScalar(0.0001));")
    pg.wait_for_timeout(9000)
    pg.screenshot(path=str(here / "house_shot.png"))
    b.close()
print("OK")

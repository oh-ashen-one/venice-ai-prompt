"""Render game.html at the given moments (seconds) into shots/ and print console errors.
usage: python shot.py 0 6 10 15 20 25 29.9
"""
import os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

here = Path(__file__).resolve().parent
times = sorted(float(a) for a in sys.argv[1:]) or [0, 6, 10, 15, 20, 25, 29.9]
(here / "shots").mkdir(exist_ok=True)
errors = []
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True,
        args=["--use-angle=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist",
              "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1080, "height": 360})
    pg.on("console", lambda m: errors.append(m.type + ": " + m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
    pg.goto((here / "game.html").as_uri())
    pg.wait_for_timeout(3000)
    if pg.evaluate("typeof window.setTime") != "function":
        print("window.setTime is missing")
    else:
        for t in times:
            try:
                pg.evaluate(f"window.setTime({t})")
            except Exception as e:
                errors.append(f"setTime({t}) failed: {e}")
            pg.wait_for_timeout(150)
            name = f"shots/t_{t:g}.png"
            pg.screenshot(path=str(here / name))
            print("saved", name)
    b.close()
print("errors:", len(errors))
for e in errors[:15]:
    print(e.encode("ascii", "replace").decode())

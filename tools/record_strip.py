"""Deterministic recorder: load a run's game.html (unedited), drive window.setTime(i/30) for 900 frames (30s @ 30fps),
screenshot 1080x360 each, encode to strip.mp4. SwiftShader (software GL) so the Studio GPU is untouched.
usage: python record_strip.py <run_dir> <out.mp4> [frames]"""
import sys, subprocess, json
from pathlib import Path
from playwright.sync_api import sync_playwright
run = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve()
N = int(sys.argv[3]) if len(sys.argv) > 3 else 900
import os
if not os.environ.get("REC_FORCE") and (out.with_suffix(".lock").exists() or out.with_suffix(".ok").exists()):
    print(json.dumps({"skip": str(out), "why": "parallel recorder owns this strip"})); sys.exit(0)
errors = []
ff = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", "30",
    "-c:v", "png", "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-pix_fmt", "yuv420p",
    "-r", "30", str(out)], stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True, args=["--use-angle=swiftshader", "--enable-webgl",
        "--ignore-gpu-blocklist", "--enable-unsafe-swiftshader"])
    pg = b.new_page(viewport={"width": 1080, "height": 360})
    pg.on("console", lambda m: errors.append(m.type + ": " + m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
    pg.goto((run / "game.html").as_uri()); pg.wait_for_timeout(4000)
    ok = pg.evaluate("typeof window.setTime") == "function"
    if not ok:
        print("window.setTime missing"); ff.stdin.close(); ff.wait(); sys.exit(2)
    for i in range(N):
        t = i / 30
        try: pg.evaluate(f"window.setTime({t})")
        except Exception as e: errors.append(f"setTime({t:.3f}) failed: {e}")
        pg.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
        ff.stdin.write(pg.screenshot(type="png"))
        if i % 60 == 0: print("frame", i, flush=True)
    b.close()
ff.stdin.close(); ff.wait()
print(json.dumps({"out": str(out), "frames": N, "errors": len(errors), "first_errors": [e[:200] for e in errors[:10]]}))

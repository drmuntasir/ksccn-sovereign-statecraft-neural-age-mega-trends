#!/usr/bin/env python3
import os, re, subprocess
from PIL import Image, ImageChops

SRC_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "interactive")
RENDER_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "generated", "rendered_orig")

for i in (5, 6):
    html = open(os.path.join(SRC_DIR, f"0{i}.html"), encoding="utf-8").read()
    # Strip <script> blocks so pre-rendered DOM doesn't duplicate
    html_clean = re.sub(r"<script\b[^>]*>[\s\S]*?</script>", "", html, flags=re.I)
    tmp_html = f"/tmp/0{i}_noscript.html"
    open(tmp_html, "w", encoding="utf-8").write(html_clean)
    raw_png = os.path.join(RENDER_DIR, f"0{i}_raw.png")
    out_png = os.path.join(RENDER_DIR, f"0{i}_hires.png")
    cmd = [
        "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
        "--disable-dev-shm-usage", "--hide-scrollbars",
        "--force-device-scale-factor=2", "--window-size=760,2400",
        f"--screenshot={raw_png}", f"file://{tmp_html}",
    ]
    subprocess.run(cmd, capture_output=True, text=True, timeout=60, check=True)
    im = Image.open(raw_png).convert("RGB")
    bg = Image.new("RGB", im.size, (255, 255, 255))
    diff = ImageChops.difference(im, bg)
    bbox = diff.getbbox()
    if bbox:
        pad = 24
        im = im.crop((max(0, bbox[0]-pad), max(0, bbox[1]-pad), min(im.width, bbox[2]+pad), min(im.height, bbox[3]+pad)))
    im.save(out_png, "PNG", optimize=True)
    print(f"Clean 0{i}_hires.png: {im.size}")

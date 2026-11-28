#!/usr/bin/env python3
"""Build rendezvous.html (the GitHub Pages build) from game-src.html.

1. Shrinks every image in assets/ into assets/web/ (skipped when already up to date).
2. Writes assets/embedded.js: window.ASSETS with each image as a data URI.
3. Swaps embedded.js into game-src.html and writes rendezvous.html.

The music stays a separate file here; apps-script/build.py inlines it for the Google Site.
Run from anywhere:
    python3 build.py
"""
import base64
import json
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "assets"
WEB = SRC / "web"
OUT = ROOT / "rendezvous.html"

# Longest side in pixels and JPEG quality for each kind of image, by filename prefix.
SIZES = {
    "board-": (1600, 78),
    "mini-": (1024, 64),
    "contest-": (1280, 70),
    "bg-": (1024, 62),
    "journey-": (640, 66),
    "char-": (560, 70),
    "card-": (480, 64),
    "icon-": (256, 75),
}


def shrink(src: Path, dst: Path) -> None:
    longest, quality = next((v for k, v in SIZES.items() if src.name.startswith(k)), (800, 72))
    im = Image.open(src).convert("RGB")
    im.thumbnail((longest, longest), Image.LANCZOS)
    im.save(dst, "JPEG", quality=quality, optimize=True, progressive=True)


WEB.mkdir(exist_ok=True)
assets = {}
for src in sorted(SRC.glob("*.jpg")):
    dst = WEB / src.name
    if not dst.exists() or dst.stat().st_mtime < max(src.stat().st_mtime, Path(__file__).stat().st_mtime):
        shrink(src, dst)
    key = src.stem.replace("-", "_")
    assets[key] = "data:image/jpeg;base64," + base64.b64encode(dst.read_bytes()).decode()

# ----- Sprites: green-screen PNGs become transparent, trimmed PNGs -----

def key_out_green(im: Image.Image) -> Image.Image:
    """Make the flat #00FF00 background transparent, with soft edges and no green fringe."""
    a = np.asarray(im.convert("RGB")).astype(np.int32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    greenness = g - np.maximum(r, b)
    alpha = np.clip(255 - (greenness - 30) * 255 // 90, 0, 255)
    g = np.minimum(g, np.maximum(r, b) + 10)  # despill the edges
    out = np.dstack([r, g, b, alpha]).astype(np.uint8)
    return Image.fromarray(out)


def segments(mask: np.ndarray, axis: int) -> list:
    """Runs of rows (axis=1) or columns (axis=0) that contain any sprite pixels."""
    hit = mask.any(axis=axis)
    runs, start = [], None
    for i, h in enumerate(hit):
        if h and start is None:
            start = i
        if not h and start is not None:
            runs.append((start, i))
            start = None
    if start is not None:
        runs.append((start, len(hit)))
    return runs


def cells(im: Image.Image) -> list:
    """Cut a green-screen sheet into its sprites: bands of rows, then columns within each band."""
    rgba = key_out_green(im)
    mask = np.asarray(rgba)[..., 3] > 40
    out = []
    for y0, y1 in segments(mask, 1):
        for x0, x1 in segments(mask[y0:y1], 0):
            if (x1 - x0) * (y1 - y0) < mask.size * 0.004:
                continue  # specks
            box = rgba.crop((x0, y0, x1, y1))
            out.append((box, x0 == 0 or x1 == mask.shape[1]))
    return out


def save_png(im: Image.Image, name: str, height: int) -> str:
    im = im.crop(im.getbbox())
    if im.height > height:
        im = im.resize((round(im.width * height / im.height), height), Image.LANCZOS)
    dst = WEB / name
    im.save(dst, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(dst.read_bytes()).decode()


def rider_seat(im: Image.Image) -> list:
    """Where a seated rider's seat is, as fractions of the trimmed picture.

    Reading down the rider's back edge, the outline jumps forward just below the seat
    (only the shin and foot are left). The seat is the row above that jump, a little in from the back."""
    a = np.asarray(im)[..., 3] > 120
    h, w = a.shape
    left = [np.nonzero(row)[0].min() if row.any() else w for row in a]
    for y in range(int(h * 0.4), int(h * 0.95)):
        if left[y] - min(left[y - 6:y]) > w * 0.12:
            # A long slanted tunic hides the jump, so the seat is never lower than 74% down
            y = min(y - 2, int(h * 0.74))
            back = min(left[y - 6:y + 1])
            return [round(float((back + w * 0.1) / w), 3), round(float(y / h), 3)]
    return [0.35, 0.6]


rider_seats = {}
for src in sorted(SRC.glob("rider-*.png")):
    im = key_out_green(Image.open(src))
    im = im.crop(im.getbbox())
    rider_seats[src.stem.split("-", 1)[1]] = rider_seat(im)
    assets[src.stem.replace("-", "_")] = save_png(im, src.name, 360)

def seat_of(frame: Image.Image) -> list:
    """The middle of the striped saddle blanket, as fractions of the frame (the game offsets it to the seat).

    The red stripes are too close to the coat color, so this finds the cream stripes, looking only in
    the middle of the horse (the white blaze and socks are at the edges)."""
    a = np.asarray(frame).astype(np.int32)
    h, w = a.shape[:2]
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    cream = (al > 200) & (r > 195) & (g > 170) & (b > 130) & (r - b < 90)
    cream[: int(h * 0.15)] = False
    cream[int(h * 0.75):] = False
    cream[:, : int(w * 0.2)] = False
    cream[:, int(w * 0.78):] = False
    ys, xs = np.nonzero(cream)
    if len(xs) < 20:
        return [0.5, 0.4]
    x = float(np.median(xs))
    y = float(np.median(ys))
    return [round(x / w, 3), round(y / h, 3)]


# The horse: sprite-horse.png has 8 gallop frames, then 3 jump frames (take-off, mid-air, landing).
# Each horse is cut out by finding it, not by a fixed grid, since the rows aren't evenly spaced.
# Until the sheet exists, the one uncropped horse from the old jump sheet stands in for every frame.
horse = {"run": [], "jump": []}
sheet = SRC / "sprite-horse.png"
if sheet.exists():
    frames = [f for f, _ in cells(Image.open(sheet))]
    horse["run"], horse["jump"] = frames[:8], frames[8:11]
elif (SRC / "sprite-horse-jump.png").exists():
    found = [f for f, cut in cells(Image.open(SRC / "sprite-horse-jump.png")) if not cut]
    stand_in = max(found, key=lambda f: f.width / f.height)
    horse["run"], horse["jump"] = [stand_in], [stand_in]
meta = {"run": len(horse["run"]), "jump": len(horse["jump"]), "seat": {}, "riders": rider_seats}
for kind, frames in horse.items():
    meta["seat"][kind] = []
    for i, f in enumerate(frames):
        f = f.crop(f.getbbox())
        meta["seat"][kind].append(seat_of(f))
        assets[f"horse_{kind}_{i + 1}"] = save_png(f, f"horse-{kind}-{i + 1}.png", 300)

js = "window.ASSETS = " + json.dumps(assets) + ";\nwindow.HORSE_FRAMES = " + json.dumps(meta) + ";"
(SRC / "embedded.js").write_text(js + "\n")

html = (ROOT / "game-src.html").read_text()
assert "/* ASSETS_PLACEHOLDER */" in html, "ASSETS_PLACEHOLDER not found in game-src.html"
OUT.write_text(html.replace("/* ASSETS_PLACEHOLDER */", js))
print(f"{len(assets)} images, horse frames {meta}. Wrote {OUT.name} ({OUT.stat().st_size / 1e6:.2f} MB)")

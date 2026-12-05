#!/usr/bin/env python3
"""Build Outpost Times stamp logo variants, favicons and Telegram avatars.

Source artwork: assets/logo-stamp-source.jpg (terracotta stamp on cream).
Re-run any time the source changes:  python3 make_logo_assets.py
"""
from __future__ import annotations

import os
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
SOURCE = ASSETS / "logo-stamp-source.jpg"
CREAM = (255, 249, 237)  # sampled from the source artwork
TERRACOTTA = (195, 86, 70)
WORKSPACE = Path("/workspace")

OSWALD = "/usr/share/fonts/truetype/sand-box/google/Oswald/Oswald-VariableFont_wght.ttf"
LIBRE = "/usr/share/fonts/truetype/sand-box/google/Libre Franklin/LibreFranklin-VariableFont_wght.ttf"
NEWS_BOLD = "/usr/share/fonts/truetype/sand-box/google/News Cycle/NewsCycle-Bold.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path: str, size: int, weight: int | None = None) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(path, size)
    if weight is not None and hasattr(f, "set_variation_by_axes"):
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def extract_stamp(src: Image.Image) -> Image.Image:
    """Remove the cream paper, keep the red ink, crop tightly around the seal."""
    rgb = src.convert("RGB")
    arr = np.asarray(rgb).astype(np.float32)
    cream = np.array(CREAM, dtype=np.float32)
    dist = np.linalg.norm(arr - cream, axis=2)
    # Soft unmix so anti-aliased edges stay clean.
    t0, t1 = 16.0, 58.0
    alpha = np.clip((dist - t0) / (t1 - t0), 0.0, 1.0)
    a3 = alpha[..., None]
    unmixed = np.clip((arr - cream * (1.0 - a3)) / np.maximum(a3, 1e-5), 0, 255)
    rgba = np.dstack([unmixed, alpha * 255]).astype(np.uint8)
    im = Image.fromarray(rgba, "RGBA")

    # Tight square crop around ink with a little padding.
    ys, xs = np.where(alpha > 0.12)
    if len(xs) == 0:
        return im
    pad = int(round(0.02 * max(im.size)))
    x0, x1 = max(0, xs.min() - pad), min(im.width, xs.max() + pad + 1)
    y0, y1 = max(0, ys.min() - pad), min(im.height, ys.max() + pad + 1)
    side = max(x1 - x0, y1 - y0)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    left = max(0, cx - side // 2)
    top = max(0, cy - side // 2)
    right = min(im.width, left + side)
    bottom = min(im.height, top + side)
    left = max(0, right - side)
    top = max(0, bottom - side)
    return im.crop((left, top, right, bottom))


def white_ink(stamp: Image.Image) -> Image.Image:
    out = Image.new("RGBA", stamp.size, (255, 255, 255, 0))
    r, g, b, a = stamp.split()
    white = Image.new("RGB", stamp.size, (255, 255, 255))
    out = Image.merge("RGBA", (*white.split(), a))
    return out


def on_cream(stamp: Image.Image, size: int, fill_ratio: float = 0.86) -> Image.Image:
    canvas = Image.new("RGB", (size, size), CREAM)
    target = max(1, int(size * fill_ratio))
    s = stamp.convert("RGBA")
    s = s.resize((target, target), Image.Resampling.LANCZOS)
    x = (size - target) // 2
    canvas.paste(s, (x, x), s)
    return canvas


def paste_centered(canvas: Image.Image, stamp: Image.Image, fill_ratio: float) -> None:
    size = min(canvas.size)
    target = max(1, int(size * fill_ratio))
    s = stamp.convert("RGBA").resize((target, target), Image.Resampling.LANCZOS)
    x = (canvas.width - target) // 2
    y = (canvas.height - target) // 2
    canvas.paste(s, (x, y), s)


def make_favicons(stamp: Image.Image) -> dict[str, Image.Image]:
    # Small sizes stay on cream so the seal reads as a circle against any tab.
    out = {
        "favicon-16.png": on_cream(stamp, 16, 0.92),
        "favicon-32.png": on_cream(stamp, 32, 0.90),
        "apple-touch-icon.png": on_cream(stamp, 180, 0.82),
        "icon-192.png": on_cream(stamp, 192, 0.82),
        "icon-512.png": on_cream(stamp, 512, 0.82),
    }
    return out


def save_ico(favicon32: Image.Image, favicon16: Image.Image, path: Path) -> None:
    # Pillow writes a multi-size ICO from a list of images.
    ico32 = favicon32.convert("RGBA").resize((32, 32), Image.Resampling.LANCZOS)
    ico16 = favicon16.convert("RGBA").resize((16, 16), Image.Resampling.LANCZOS)
    ico32.save(path, format="ICO", sizes=[(16, 16), (32, 32)], append_images=[ico16])


def make_channel_avatar(stamp: Image.Image, size: int = 1024) -> Image.Image:
    """Stamp on cream, padded so a circular crop does not clip the lettering."""
    return on_cream(stamp, size, fill_ratio=0.76)


def make_chat_avatar(stamp: Image.Image, size: int = 1024) -> Image.Image:
    """Same padded seal, with a CHAT badge kept inside a circular crop."""
    canvas = Image.new("RGB", (size, size), CREAM)
    fill = 0.66
    target = int(size * fill)
    s = stamp.convert("RGBA").resize((target, target), Image.Resampling.LANCZOS)
    x = (size - target) // 2
    y = int(size * 0.07)
    canvas.paste(s, (x, y), s)
    draw = ImageDraw.Draw(canvas)
    label = "CHAT"
    f = font(OSWALD if os.path.exists(OSWALD) else DEJAVU_B, int(size * 0.088), 700)
    bbox = draw.textbbox((0, 0), label, font=f)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = int(size * 0.042), int(size * 0.016)
    bw, bh = tw + pad_x * 2, th + pad_y * 2
    cx = size // 2
    by = y + target + int(size * 0.012)
    max_bottom = int(size * 0.90)
    if by + bh > max_bottom:
        by = max_bottom - bh
    box = [cx - bw // 2, by, cx - bw // 2 + bw, by + bh]
    radius = bh // 2
    shadow = [box[0] + 2, box[1] + 3, box[2] + 2, box[3] + 3]
    draw.rounded_rectangle(shadow, radius=radius, fill=(80, 30, 24))
    draw.rounded_rectangle(box, radius=radius, fill=TERRACOTTA)
    tx = cx - tw // 2 - bbox[0]
    ty = by + pad_y - bbox[1]
    draw.text((tx, ty), label, font=f, fill=(255, 249, 237))
    return canvas


def make_og(stamp: Image.Image, size=(1200, 630)) -> Image.Image:
    w, h = size
    canvas = Image.new("RGB", size, CREAM)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((0, 0, w, 18), fill=TERRACOTTA)
    # Stamp on the left
    mark = on_cream(stamp, 420, 0.92)
    # mark already cream, just paste the transparent stamp at left
    s = stamp.convert("RGBA").resize((380, 380), Image.Resampling.LANCZOS)
    canvas.paste(s, (70, (h - 380) // 2 + 4), s)
    # Wordmark
    title = font(OSWALD if os.path.exists(OSWALD) else DEJAVU_B, 86, 600)
    sub = font(LIBRE if os.path.exists(LIBRE) else DEJAVU_B, 28, 500)
    x = 500
    y = 200
    draw.text((x, y), "Outpost Times", font=title, fill=(62, 36, 28))
    tb = draw.textbbox((x, y), "Outpost Times", font=title)
    y2 = tb[3] + 22
    draw.text((x, y2), "News and guides for people living abroad", font=sub, fill=(120, 80, 68))
    y3 = y2 + 44
    draw.text((x, y3), "Новости и гиды для тех, кто живёт за границей", font=sub, fill=(120, 80, 68))
    return canvas


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    src = Image.open(SOURCE)
    stamp = extract_stamp(src)
    stamp = stamp.resize((1024, 1024), Image.Resampling.LANCZOS)
    white = white_ink(stamp)

    stamp.save(ASSETS / "logo-stamp.png", "PNG")
    white.save(ASSETS / "logo-stamp-white.png", "PNG")

    logo = on_cream(stamp, 512, 0.90)
    logo.save(ASSETS / "logo.png", "PNG")
    # White-ink mark on transparent square, for dark backgrounds.
    white_sq = Image.new("RGBA", (512, 512), (0, 0, 0, 0))
    wmark = white.resize((460, 460), Image.Resampling.LANCZOS)
    white_sq.paste(wmark, (26, 26), wmark)
    white_sq.save(ASSETS / "logo-white.png", "PNG")

    favs = make_favicons(stamp)
    for name, im in favs.items():
        im.save(ASSETS / name, "PNG")
    save_ico(favs["favicon-32.png"], favs["favicon-16.png"], ASSETS / "favicon.ico")

    channel = make_channel_avatar(stamp, 1024)
    chat = make_chat_avatar(stamp, 1024)
    channel.save(ASSETS / "ot-channel.png", "PNG")
    chat.save(ASSETS / "ot-chat.png", "PNG")
    WORKSPACE.mkdir(parents=True, exist_ok=True)
    channel.save(WORKSPACE / "ot_channel_v2.png", "PNG")
    chat.save(WORKSPACE / "ot_chat_v2.png", "PNG")

    og = make_og(stamp)
    og.save(ASSETS / "og.png", "PNG")

    print("wrote logo assets to", ASSETS)
    for p in sorted(ASSETS.iterdir()):
        print(" ", p.name, p.stat().st_size)


if __name__ == "__main__":
    main()

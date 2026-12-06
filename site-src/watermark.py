#!/usr/bin/env python3
"""Watermark every published Outpost Times article/news image.

Originals live in site-src/img-src/ (never watermarked). The build writes
watermarked copies to docs/assets/img/. Running this twice is a no-op on
already-processed outputs: we always start from the source file, and a
manifest of (source hash + logo hash + params) skips unchanged work.

If a daily routine drops a new, un-marked image straight into docs/assets/img/,
it is copied into img-src first and then watermarked — never watermarked twice.

Usage:
    python3 watermark.py                  # process the site folders
    python3 watermark.py IMG [OUT]        # watermark one file (OUT optional)
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
SRC_DIR = ROOT / "img-src"
OUT_DIR = REPO / "docs" / "assets" / "img"
ASSETS = ROOT / "assets"
MANIFEST_PATH = SRC_DIR / ".watermark-manifest.json"
WM_VERSION = "v4"
MAX_WEBP = 200 * 1024  # bytes
STAMP_RATIO = 0.13          # ~12–15% of image width
STAMP_OPACITY = 0.70        # 60–70%
MARGIN_RATIO = 0.025
TEXT = "outposttimes.com"
WM_TAG = "outposttimes-wm:v1"
IMAGE_EXT = {".jpg", ".jpeg", ".png", ".webp"}
SKIP_PREFIXES = ("logo", "favicon", "icon-", "apple-touch", "ot-channel", "ot-chat")

FONT_PATHS = [
    "/usr/share/fonts/truetype/sand-box/google/Libre Franklin/LibreFranklin-VariableFont_wght.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def _font(size: int) -> ImageFont.FreeTypeFont:
    for p in FONT_PATHS:
        if os.path.exists(p):
            f = ImageFont.truetype(p, size)
            if hasattr(f, "set_variation_by_axes"):
                try:
                    f.set_variation_by_axes([600])
                except Exception:
                    pass
            return f
    return ImageFont.load_default()


def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def load_manifest() -> dict:
    if MANIFEST_PATH.exists():
        try:
            return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
    return {}


def save_manifest(data: dict) -> None:
    SRC_DIR.mkdir(parents=True, exist_ok=True)
    tmp = MANIFEST_PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=1, sort_keys=True), encoding="utf-8")
    tmp.replace(MANIFEST_PATH)


def has_marker(path: Path) -> bool:
    try:
        im = Image.open(path)
    except Exception:
        return False
    info = im.info or {}
    comment = info.get("comment") or b""
    if isinstance(comment, bytes):
        comment = comment.decode("utf-8", "ignore")
    if WM_TAG in str(comment):
        return True
    xmp = info.get("xmp") or b""
    if isinstance(xmp, bytes):
        xmp = xmp.decode("utf-8", "ignore")
    if WM_TAG in str(xmp):
        return True
    desc = str(info.get("description") or "")
    return WM_TAG in desc


def _xmp() -> bytes:
    return (
        '<?xpacket begin="" id="W5M0MpCehiHzreSzNTczkc9d"?>'
        '<x:xmpmeta xmlns:x="adobe:ns:meta/">'
        '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
        '<rdf:Description xmlns:dc="http://purl.org/dc/elements/1.1/"'
        f' dc:identifier="{WM_TAG}"/>'
        "</rdf:RDF></x:xmpmeta><?xpacket end=\"w\"?>"
    ).encode("utf-8")


def region_luminance(im: Image.Image, box: tuple[int, int, int, int]) -> float:
    crop = im.convert("RGB").crop(box).resize((32, 32), Image.Resampling.BOX)
    px = crop.load()
    w, h = crop.size
    total = 0.0
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            total += 0.2126 * r + 0.7152 * g + 0.0722 * b
    return total / max(1, w * h)


def load_stamps() -> tuple[Image.Image, Image.Image]:
    red = Image.open(ASSETS / "logo-stamp.png").convert("RGBA")
    white_path = ASSETS / "logo-stamp-white.png"
    if white_path.exists():
        white = Image.open(white_path).convert("RGBA")
    else:
        r, g, b, a = red.split()
        white = Image.merge("RGBA", (
            Image.new("L", red.size, 255),
            Image.new("L", red.size, 255),
            Image.new("L", red.size, 255),
            a,
        ))
    return red, white


def _apply_opacity(im: Image.Image, opacity: float) -> Image.Image:
    if opacity >= 0.999:
        return im
    r, g, b, a = im.split()
    a = ImageEnhance.Brightness(a).enhance(opacity)
    return Image.merge("RGBA", (r, g, b, a))


def watermark_image(im: Image.Image, stamps: tuple[Image.Image, Image.Image] | None = None) -> Image.Image:
    """Return a watermarked copy of im (RGB or RGBA). Idempotent if already marked in pixels? No —
    callers must pass an unmarked original. This function always applies one stamp."""
    if stamps is None:
        stamps = load_stamps()
    red, white = stamps
    base = im.convert("RGBA")
    w, h = base.size
    stamp_w = max(32, int(round(w * STAMP_RATIO)))
    # Keep the seal square
    stamp_h = stamp_w
    font_size = max(10, int(round(w * 0.018)))
    font = _font(font_size)
    # Measure text
    tmp = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    tb = tmp.textbbox((0, 0), TEXT, font=font)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    gap = max(2, int(round(stamp_w * 0.06)))
    block_w = max(stamp_w, tw)
    block_h = stamp_h + gap + th
    margin = max(8, int(round(w * MARGIN_RATIO)))
    x = max(0, w - margin - block_w)
    y = max(0, h - margin - block_h)
    # Choose ink by luminance of the destination corner (white on dark, terracotta on light).
    sample = (max(0, x - 4), max(0, y - 4), min(w, x + block_w + 4), min(h, y + block_h + 4))
    lum = region_luminance(base, sample)
    stamp = (white if lum < 140 else red).copy()
    stamp = stamp.resize((stamp_w, stamp_h), Image.Resampling.LANCZOS)
    stamp = _apply_opacity(stamp, STAMP_OPACITY)
    ink = (255, 255, 255, int(255 * STAMP_OPACITY)) if lum < 140 else (195, 86, 70, int(255 * STAMP_OPACITY))
    shadow = (0, 0, 0, int(255 * 0.45)) if lum < 140 else (255, 255, 255, int(255 * 0.55))

    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    sx = x + (block_w - stamp_w) // 2
    # Soft disc behind the seal so it stays readable on busy photos.
    disc = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ddisc = ImageDraw.Draw(disc)
    cx, cy = sx + stamp_w // 2, y + stamp_h // 2
    rad = int(stamp_w * 0.54)
    fill = (10, 12, 16, 110) if lum < 140 else (255, 249, 237, 130)
    ddisc.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=fill)
    # A thin capsule behind the URL
    tx0, ty0 = x + (block_w - tw) // 2 - 6, y + stamp_h + gap - 2
    tx1, ty1 = tx0 + tw + 12, ty0 + th + 8
    ddisc.rounded_rectangle((tx0, ty0, tx1, ty1), radius=th, fill=fill)
    blur = max(2, stamp_w // 28)
    disc = disc.filter(ImageFilter.GaussianBlur(radius=blur))
    layer = Image.alpha_composite(layer, disc)
    layer.paste(stamp, (sx, y), stamp)
    draw = ImageDraw.Draw(layer)
    tx = x + (block_w - tw) // 2 - tb[0]
    ty = y + stamp_h + gap - tb[1]
    # Soft contrast stroke so the URL stays readable on busy photos.
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, 1), (-1, 1), (1, -1)):
        draw.text((tx + dx, ty + dy), TEXT, font=font, fill=shadow)
    draw.text((tx, ty), TEXT, font=font, fill=ink)
    out = Image.alpha_composite(base, layer)
    if im.mode == "RGB" or im.mode == "L" or (im.mode == "P"):
        return out.convert("RGB")
    return out


def save_watermarked(im: Image.Image, dest: Path, like: Path | None = None) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    ext = dest.suffix.lower()
    xmp = _xmp()
    if ext in {".jpg", ".jpeg"}:
        im.convert("RGB").save(
            dest, "JPEG", quality=90, optimize=True, comment=WM_TAG.encode(), xmp=xmp
        )
    elif ext == ".webp":
        # Keep every published WebP at or under MAX_WEBP bytes (page-weight budget).
        import io
        q, img = 80, im
        while True:
            buf = io.BytesIO()
            img.save(buf, "WEBP", quality=q, method=6, xmp=xmp)
            if buf.tell() <= MAX_WEBP:
                break
            if q > 30:
                q -= 7
            else:  # very detailed photos: shrink slightly (same aspect ratio) instead of crushing quality
                img = img.resize((int(img.width * 0.9), int(img.height * 0.9)), Image.LANCZOS)
        dest.write_bytes(buf.getvalue())
    elif ext == ".png":
        im.save(dest, "PNG", xmp=xmp)
    else:
        im.save(dest)
    # Pillow may drop XMP/comment on some formats; that's fine — the manifest is authoritative.


def process_file(src: Path, dest: Path, stamps, manifest: dict, force: bool = False) -> str:
    key = dest.name
    src_h = file_hash(src)
    logo_h = file_hash(ASSETS / "logo-stamp.png")
    sig = f"{WM_VERSION}:{STAMP_RATIO}:{STAMP_OPACITY}:{src_h}:{logo_h}"
    prev = manifest.get(key, {})
    if not force and dest.exists() and prev.get("sig") == sig and has_marker(dest):
        return "skip"
    # If dest exists, is marked, and sig matches even without has_marker (webp), skip when size>0
    if not force and dest.exists() and prev.get("sig") == sig:
        return "skip"
    im = Image.open(src)
    marked = watermark_image(im, stamps)
    save_watermarked(marked, dest, like=src)
    manifest[key] = {"sig": sig, "src": src.name, "version": WM_VERSION}
    return "wrote"


def ingest_unmarked_outputs(stamps, manifest: dict) -> int:
    """Copy new unmarked images from docs/assets/img into img-src, then they get processed."""
    if not OUT_DIR.exists():
        return 0
    n = 0
    for dest in sorted(OUT_DIR.iterdir()):
        if not dest.is_file() or dest.suffix.lower() not in IMAGE_EXT:
            continue
        if dest.name.startswith(SKIP_PREFIXES) or dest.name.startswith("."):
            continue
        src = SRC_DIR / dest.name
        if src.exists():
            continue
        # Already watermarked (from a previous run whose source was removed) — do not re-ingest.
        if has_marker(dest) or dest.name in manifest:
            continue
        SRC_DIR.mkdir(parents=True, exist_ok=True)
        shutil.copy2(dest, src)
        n += 1
        print(f"  ingested {dest.name} -> img-src")
    return n


def publish_existing_sources(stamps, manifest: dict) -> tuple[int, int]:
    written = skipped = 0
    if not SRC_DIR.exists():
        return 0, 0
    for src in sorted(SRC_DIR.iterdir()):
        if not src.is_file() or src.suffix.lower() not in IMAGE_EXT:
            continue
        if src.name.startswith("."):
            continue
        dest = OUT_DIR / src.name
        action = process_file(src, dest, stamps, manifest)
        if action == "wrote":
            written += 1
        else:
            skipped += 1
    return written, skipped


def seed_sources_from_docs() -> int:
    """First-run helper: copy current published images into img-src if missing."""
    if not OUT_DIR.exists():
        return 0
    n = 0
    SRC_DIR.mkdir(parents=True, exist_ok=True)
    for dest in sorted(OUT_DIR.iterdir()):
        if not dest.is_file() or dest.suffix.lower() not in IMAGE_EXT:
            continue
        src = SRC_DIR / dest.name
        if src.exists():
            continue
        if has_marker(dest):
            continue
        shutil.copy2(dest, src)
        n += 1
    return n


def run() -> None:
    if not (ASSETS / "logo-stamp.png").exists():
        raise SystemExit("logo-stamp.png missing — run make_logo_assets.py first")
    SRC_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    seeded = seed_sources_from_docs()
    stamps = load_stamps()
    manifest = load_manifest()
    ingested = ingest_unmarked_outputs(stamps, manifest)
    written, skipped = publish_existing_sources(stamps, manifest)
    save_manifest(manifest)
    print(
        f"watermark: seeded {seeded}, ingested {ingested}, "
        f"wrote {written}, skipped {skipped} -> {OUT_DIR}"
    )


def watermark_path(src: Path, dest: Path | None = None) -> Path:
    stamps = load_stamps()
    im = Image.open(src)
    marked = watermark_image(im, stamps)
    dest = dest or src.with_name(src.stem + "_wm" + src.suffix)
    save_watermarked(marked, dest, like=src)
    print(f"wrote {dest}")
    return dest


def main(argv: list[str] | None = None) -> None:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv:
        src = Path(argv[0])
        dest = Path(argv[1]) if len(argv) > 1 else None
        watermark_path(src, dest)
        return
    run()


if __name__ == "__main__":
    main()

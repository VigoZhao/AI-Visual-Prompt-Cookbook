#!/usr/bin/env python3
"""Generate gallery thumbnails.

- assets/thumbs/<slug>-16x9.jpg: 640px wide q72, from preview-16x9.jpg (README gallery, gallery cards)
- assets/cards/<slug>.jpg: 360px wide q60, from preview-9x16.jpg
- a .webp next to each of them, about half the size: the website loads these

JPEGs use macOS `sips` when it is available and Pillow elsewhere (Linux,
Windows, CI). WebP always needs Pillow (pip install pillow).
Skips thumbnails that are already newer than their source. Run after adding or
updating any style preview, before updating the README galleries.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STYLES_DIR = ROOT / "styles"
THUMBS_DIR = ROOT / "assets" / "thumbs"
CARDS_DIR = ROOT / "assets" / "cards"

# (source preview, output path pattern, width, quality)
JOBS = (
    ("preview-16x9.jpg", THUMBS_DIR / "{slug}-16x9.jpg", 640, 72),
    ("preview-9x16.jpg", CARDS_DIR / "{slug}.jpg", 360, 60),
    ("preview-16x9.jpg", THUMBS_DIR / "{slug}-16x9.webp", 640, 75),
    ("preview-9x16.jpg", CARDS_DIR / "{slug}.webp", 360, 72),
)


def resize_with_sips(source: Path, out: Path, width: int, quality: int) -> str | None:
    result = subprocess.run(
        [
            "sips",
            "--resampleWidth", str(width),
            "-s", "format", "jpeg",
            "-s", "formatOptions", str(quality),
            str(source),
            "--out", str(out),
        ],
        capture_output=True,
    )
    if result.returncode != 0:
        return result.stderr.decode().strip() or f"sips exited with status {result.returncode}"
    return None


def resize_with_pillow(source: Path, out: Path, width: int, quality: int) -> str | None:
    try:
        from PIL import Image
    except ImportError:
        return "Pillow is required (pip install pillow)"
    try:
        with Image.open(source) as im:
            im = im.convert("RGB")
            height = round(im.height * width / im.width)
            im = im.resize((width, height), Image.LANCZOS)
            if out.suffix == ".webp":
                im.save(out, "WEBP", quality=quality, method=6)
            else:
                im.save(out, "JPEG", quality=quality, optimize=True)
    except OSError as error:
        return str(error)
    return None


def main() -> int:
    THUMBS_DIR.mkdir(parents=True, exist_ok=True)
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    resize_jpeg = resize_with_sips if shutil.which("sips") else resize_with_pillow
    generated = skipped = failed = 0

    style_dirs = sorted(p for p in STYLES_DIR.iterdir() if p.is_dir())
    for style_dir in style_dirs:
        for source_name, pattern, width, quality in JOBS:
            source = style_dir / source_name
            if not source.exists():
                print(f"WARN: missing source preview: {source}", file=sys.stderr)
                failed += 1
                continue
            thumb = Path(str(pattern).format(slug=style_dir.name))
            if thumb.exists() and thumb.stat().st_mtime >= source.stat().st_mtime:
                skipped += 1
                continue
            resize = resize_with_pillow if thumb.suffix == ".webp" else resize_jpeg
            error = resize(source, thumb, width, quality)
            if error:
                print(f"FAIL: {style_dir.name}: {error}", file=sys.stderr)
                failed += 1
            else:
                generated += 1

    print(f"thumbnails: {generated} generated, {skipped} up to date, {failed} failed")
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())

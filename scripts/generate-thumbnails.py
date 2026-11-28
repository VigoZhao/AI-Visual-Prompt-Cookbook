#!/usr/bin/env python3
"""Generate gallery thumbnails.

- assets/thumbs/<slug>-16x9.jpg: 640px wide q72, from preview-16x9.jpg (README gallery, gallery cards)
- assets/cards/<slug>.jpg: 360px wide q60, from preview-9x16.jpg (9:16 cards on hub pages)

Uses macOS `sips` to resample.
Skips thumbnails that are already newer than their source. Run after adding or
updating any style preview, before updating the README galleries.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STYLES_DIR = ROOT / "styles"
THUMBS_DIR = ROOT / "assets" / "thumbs"
CARDS_DIR = ROOT / "assets" / "cards"

# (source preview, output path pattern, width, JPEG quality)
JOBS = (
    ("preview-16x9.jpg", THUMBS_DIR / "{slug}-16x9.jpg", "640", "72"),
    ("preview-9x16.jpg", CARDS_DIR / "{slug}.jpg", "360", "60"),
)


def main() -> int:
    THUMBS_DIR.mkdir(parents=True, exist_ok=True)
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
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
            result = subprocess.run(
                [
                    "sips",
                    "--resampleWidth", width,
                    "-s", "format", "jpeg",
                    "-s", "formatOptions", quality,
                    str(source),
                    "--out", str(thumb),
                ],
                capture_output=True,
            )
            if result.returncode != 0:
                print(f"FAIL: {style_dir.name}: {result.stderr.decode().strip()}", file=sys.stderr)
                failed += 1
            else:
                generated += 1

    print(f"thumbnails: {generated} generated, {skipped} up to date, {failed} failed")
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())

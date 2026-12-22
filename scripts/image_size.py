"""Read image dimensions with the standard library only (CI has no Pillow)."""

from __future__ import annotations

import struct
from pathlib import Path


def jpeg_size(path: Path) -> tuple[int, int]:
    """Read (width, height) from a JPEG's SOF marker without Pillow."""
    with path.open("rb") as file:
        if file.read(2) != b"\xff\xd8":
            raise ValueError(f"{path} is not a JPEG")
        while True:
            byte = file.read(1)
            while byte and byte != b"\xff":
                byte = file.read(1)
            while byte == b"\xff":
                byte = file.read(1)
            if not byte:
                raise ValueError(f"{path}: no SOF marker found")
            marker = byte[0]
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                continue
            length = struct.unpack(">H", file.read(2))[0]
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">xHH", file.read(5))
                return width, height
            file.seek(length - 2, 1)

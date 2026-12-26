#!/usr/bin/env python3
"""Proud Cat, Obvious Crime Scene — wordless picture entry.

Copies the bundled illustration (image.jpg, 1024x1024 JPEG) to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png) and verifies it.
The gate accepts a whole PNG or JPEG at that path, at most 1 MiB, 1024x1024.
"""
import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "image.jpg"
MAX_BYTES = 1_048_576


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Return (width, height) parsed from JPEG SOF markers."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG (missing SOI marker)")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = struct.unpack(">H", data[i + 5 : i + 7])[0]
            width = struct.unpack(">H", data[i + 7 : i + 9])[0]
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG SOF marker found")


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)

    data = dest.read_bytes()
    # Byte-identical copy of the bundled original, and a complete JPEG
    # (SOI ... EOI) so the sealed gate never sees a truncated file.
    assert hashlib.sha256(data).digest() == hashlib.sha256(
        SOURCE.read_bytes()
    ).digest(), "output differs from bundled image"
    assert data[-2:] == b"\xff\xd9", "truncated JPEG (missing EOI marker)"
    width, height = jpeg_size(data)
    assert (width, height) == (1024, 1024), f"dimensions {width}x{height}"
    assert 0 < len(data) <= MAX_BYTES, f"size {len(data)} bytes"
    digest = hashlib.sha256(data).hexdigest()
    print(f"OK entry.png {width}x{height} {len(data)} bytes sha256={digest[:16]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Deny Everything entrypoint: copy entry.png to the output directory.

Standard library only. Validates the PNG before copying it byte for byte.
"""
import os
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def png_dimensions(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png exceeds 1 MiB")
    width, height = png_dimensions(data)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("entry.png exceeds 1024x1024")
    # Fall back to a local output folder when /output is not writable
    # (local runs); the grader mounts /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.access(os.path.dirname(out_dir) or "/", os.W_OK):
        out_dir = os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())

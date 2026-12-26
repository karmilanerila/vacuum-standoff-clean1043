#!/usr/bin/env python3
"""The Shadow Drew First.

Writes one wordless picture: a stubborn sock stands its ground on a rug
while its giant gunslinger shadow faces down a recoiling robot vacuum,
a lone dust bunny frozen between them. No text anywhere in the image.
"""
import os
import stat
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTWORK = HERE / "shadow-duel.jpg"
MAX_BYTES = 1_048_576


def output_path() -> Path:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.png"


def main() -> None:
    data = ARTWORK.read_bytes()
    if not data:
        raise SystemExit("artwork is empty")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"artwork too large: {len(data)} bytes")
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise SystemExit("artwork is not a whole JPEG")
    dest = output_path()
    dest.write_bytes(data)
    dest.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {dest} ({len(data)} bytes)")


if __name__ == "__main__":
    main()

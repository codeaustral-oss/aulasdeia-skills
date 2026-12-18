#!/usr/bin/env python3
"""Inspect static PNG and WebP alpha metadata and emit browser layout JSON."""
import argparse
import json
import math
import re
import struct
import sys
import zlib
from pathlib import Path
from urllib.parse import quote


def check(ok, why):
    if not ok:
        raise ValueError(why)


def png(data):
    check(data[:8] == b"\x89PNG\r\n\x1a\n", "bad PNG signature")
    pos = 8
    pixels = False
    while pos + 12 <= len(data):
        size, tag = struct.unpack_from(">I4s", data, pos)
        end = pos + size + 8
        buf = data[pos+8:end]
        check(end+4 <= len(data) and zlib.crc32(data[pos+4:end]) ==
              struct.unpack_from(">I", data, end)[0], "bad PNG chunk")
        if pos == 8:
            check(tag == b"IHDR" and size == 13, "missing IHDR")
            w, h = struct.unpack_from(">II", buf)
            mode = buf[9]
            check(mode in (0, 2, 3, 4, 6), "bad color type")
            alpha = mode in (4, 6)
        elif tag == b"tRNS":
            alpha = mode in (0, 2) or (mode == 3 and min(buf) < 255)
        elif tag == b"acTL":
            raise ValueError("animated PNG")
        elif tag == b"IDAT":
            pixels |= size > 0
        elif tag == b"IEND" and pixels and not size:
            return w, h, alpha
        pos = end + 4
    raise ValueError("incomplete PNG")


def webp(data):
    def le(buf):
        return int.from_bytes(buf, "little")

    check(data[:4] == b"RIFF" and data[8:12] == b"WEBP"
          and le(data[4:8])+8 == len(data), "bad WebP header")
    pos, canvas, image, alpha = 12, None, None, False
    while pos + 8 <= len(data):
        tag = data[pos:pos+4]
        size = le(data[pos+4:pos+8])
        buf = data[pos+8:pos+8+size]
        pos += 8 + size + size % 2
        check(pos <= len(data), "truncated WebP")
        if tag == b"VP8X":
            check(size == 10 and not buf[0] & 2, "invalid or animated WebP")
            canvas = (1+le(buf[4:7]), 1+le(buf[7:10]))
        elif tag == b"ALPH":
            alpha = size > 1
        elif tag == b"VP8L":
            check(size > 5 and buf[0] == 47, "bad VP8L")
            n = le(buf[1:5])
            image = (1+(n & 16383), 1+((n >> 14) & 16383))
            alpha = bool(n & (1 << 28))
        elif tag == b"VP8 ":
            check(size > 10 and buf[3:6] == b"\x9d\x01\x2a", "bad VP8")
            image = (le(buf[6:8]) & 16383, le(buf[8:10]) & 16383)
    check(pos == len(data) and image and canvas in (None, image), "bad WebP dimensions")
    return (*image, alpha)


def validate(path, budget):
    root = path if path.is_dir() else path.parent
    if path.is_dir():
        names = sorted((p.name for p in root.iterdir()
                        if p.suffix.lower() in (".png", ".webp")),
                       key=lambda s: [int(x) if x.isdigit() else x.lower()
                                      for x in re.split(r"(\d+)", s)])
        rows = [dict(file=name, z=len(names)-i) for i, name in enumerate(names)]
    else:
        spec = json.loads(path.read_text(encoding="utf8"))
        rows = spec["layers"] if isinstance(spec, dict) else spec
    check(isinstance(rows, list) and len(rows) >= 2, "need two or more layers")
    total, last, dims, out = 0, math.inf, None, []
    for index, row in enumerate(rows):
        name, z = row["file"], row["z"]
        check(isinstance(name, str) and Path(name).name == name and "\\" not in name,
              "expected sibling filename")
        file = root / name
        check(type(z) in (float, int) and 0 < z < last, f"{name}: expected decreasing positive z")
        check(file.is_file() and not file.is_symlink(), f"{name}: missing or linked")
        last = z
        total += file.stat().st_size
        check(total <= budget, f"{name}: exceeds byte budget")
        reader = {".png": png, ".webp": webp}.get(file.suffix.lower())
        check(reader, "expected PNG or WebP")
        w, h, alpha = reader(file.read_bytes())
        check(w and h and dims in (None, (w, h)), f"{name}: canvas mismatch")
        check(index == 0 or alpha, f"{name}: missing alpha")
        dims = w, h
        out.append(dict(src=quote(name), z=z, zIndex=index, alpha=alpha))
    for row in out:
        row["gain"] = last / row["z"]
    return dict(width=w, height=h, bytes=total, rgbaBytes=w*h*4*len(out), layers=out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="natural-order directory or JSON layers with file,z")
    parser.add_argument("--max-bytes", type=int, default=8388608, help="total compressed bytes (default 8 MiB)")
    args = parser.parse_args()
    try:
        print(json.dumps(validate(args.path, args.max_bytes), indent=2))
    except (OSError, ValueError, TypeError, KeyError, OverflowError, RecursionError) as error:
        sys.exit(f"FAIL: {error}")

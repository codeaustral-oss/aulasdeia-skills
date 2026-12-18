#!/usr/bin/env python3
"""Check declared SVG/HTML poster measurements, WCAG 2.1 contrast and type hierarchy."""
import argparse
import math
import re
import sys
from html.parser import HTMLParser
from pathlib import Path


def numbers(raw, count):
    values = tuple(map(float, raw.split()))
    if len(values) != count or not all(math.isfinite(v) for v in values):
        raise ValueError(f"expected {count} finite numbers")
    return values


def luminance(value):
    if not re.fullmatch(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?", value):
        raise ValueError("use #RGB or #RRGGBB")
    raw = value[1:]
    if len(raw) == 3:
        raw = "".join(c * 2 for c in raw)
    channels = [v / 255 for v in bytes.fromhex(raw)]
    return sum(w * (c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4)
               for w, c in zip((.2126, .7152, .0722), channels))


class Spec(HTMLParser):
    def __init__(self):
        super().__init__()
        self.trim = None
        self.rows = []

    def handle_starttag(self, tag, attrs):
        data = {key: value or "" for key, value in attrs}
        if "data-poster" in data:
            if self.trim is not None:
                raise ValueError("multiple data-poster records")
            self.trim = numbers(data["data-poster"], 2)
        if data.keys() & {"data-box", "data-fg", "data-bg", "data-size", "data-weight"}:
            self.rows.append((self.getpos()[0], data))


def check(spec, margin, ratio):
    if not spec.trim or min(spec.trim) <= 0 or not spec.rows:
        raise ValueError("supply positive data-poster dimensions and measured data-box records")
    width, height = spec.trim
    inset = min(spec.trim) * margin
    sizes = set()
    failed = False
    for line, data in spec.rows:
        try:
            x, y, w, h = numbers(data["data-box"], 4)
            size, = numbers(data["data-size"], 1)
            weight, = numbers(data.get("data-weight", "400"), 1)
            lo, hi = sorted(luminance(data[key]) for key in ("data-fg", "data-bg"))
            if min(w, h, size) <= 0 or not 1 <= weight <= 1000:
                raise ValueError("invalid extents, size or weight")
        except (ValueError, KeyError) as error:
            raise ValueError(f"line {line}: {error}") from error
        sizes.add(size)
        contrast = (hi + .05) / (lo + .05)
        target = 3 if size >= 24 or (weight >= 700 and size >= 56 / 3) else 4.5
        issues = ["contrast"] if contrast < target else []
        edges = (x, y, width - x - w, height - y - h)
        for name, space in zip(("left", "top", "right", "bottom"), edges):
            minimum = inset * (1.2 if name == "bottom" else 1)
            if space + 1e-9 < minimum:
                issues.append(f"{name} margin {space:g} < {minimum:g}")
        failed |= bool(issues)
        print(f"line {line}: {contrast:.4f}:1 required {target:g} "
              + ("FAIL " + ", ".join(issues) if issues else "PASS"))
    tiers = sorted(sizes)
    if len(tiers) < 2:
        print("FAIL scale needs at least two sizes")
        failed = True
    for small, large in zip(tiers, tiers[1:]):
        actual = large / small
        print(f"scale {small:g} to {large:g}: {actual:.4f} " + ("FAIL" if actual < ratio else "PASS"))
        failed |= actual < ratio
    print(f"{len(spec.rows)} records, {len(tiers)} sizes")
    return int(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog="Exit 0 pass, 1 failed checks, 2 invalid input.")
    parser.add_argument("spec", type=Path, help="UTF-8 file with data-poster, data-box, data-size, data-fg and data-bg")
    parser.add_argument("--margin", type=float, default=.05, help="fraction of short edge (default .05, bottom x1.2)")
    parser.add_argument("--ratio", type=float, default=1.25, help="minimum adjacent size ratio (default 1.25)")
    args = parser.parse_args()
    if not 0 <= args.margin < .45 or not math.isfinite(args.ratio) or args.ratio <= 1:
        parser.error("expected 0 <= margin < .45 and finite ratio > 1")
    try:
        if not args.spec.is_file() or args.spec.is_symlink():
            raise ValueError("expected a regular file")
        spec = Spec()
        spec.feed(args.spec.read_text(encoding="utf-8"))
        spec.close()
        return check(spec, args.margin, args.ratio)
    except (OSError, ValueError, AssertionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    sys.exit(main())

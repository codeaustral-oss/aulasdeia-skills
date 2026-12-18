#!/usr/bin/env python3
"""Read-only source review for common web interface defects."""
import argparse
import re
import sys
from pathlib import Path

EXT = {".html", ".htm", ".css", ".tsx", ".jsx"}
SKIP = {"node_modules", "dist", "build", "coverage", "vendor"}
HEX = r"#[a-f0-9]{6}\b|#[a-f0-9]{3}\b"
VIOLET = r"purple|indigo|violet|#(?:6366f1|4f46e5|8b5cf6|a855f7|9333ea|667eea|764ba2|7c3aed|800080|4b0082)"
COPY = (r"\b(?:lorem ipsum|your (?:company|brand|logo) here|john doe|acme inc|"
        r"unlock (?:your|the)|supercharge your|elevate your|game[- ]changer|"
        r"seamless(?:ly)?|next[- ]generation|revolutionize|get started|"
        r"example@example\.com|placeholder text|insert text here)\b")


def sources(path):
    if path.is_symlink():
        raise ValueError(f"symlink input: {path}")
    if path.is_dir():
        for child in sorted(path.iterdir()):
            if child.is_symlink() or child.name.startswith(".") or child.name in SKIP:
                continue
            if child.is_dir() or child.suffix.lower() in EXT:
                yield from sources(child)
    elif path.is_file() and path.suffix.lower() in EXT:
        yield path
    else:
        raise ValueError(f"expected HTML, CSS, JSX or TSX: {path}")


def light(value):
    value = value[1:]
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    rgb = [v / 255 for v in bytes.fromhex(value)]
    return sum(w * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4)
               for w, v in zip((.2126, .7152, .0722), rgb))


def inspect(source, focus):
    def matches(pattern):
        return re.finditer(pattern, source, re.I)

    for m in matches(r"(?:linear|radial|conic)-gradient\([^;{}]{0,600}|"
                     r"(?:bg-gradient-to-|bg-linear-)[^\"'<>]{0,400}|"
                     r"from-(?:purple|violet|indigo)-\d+[^\"'<>]{0,300}"):
        if re.search(VIOLET, m[0], re.I):
            yield m.start(), "gradient", "review violet gradient against brand palette"
    for m in matches(r"<(?:button|input|select|textarea)\b[^>]*>"):
        if not re.search(r"\b(?:class(?:Name)?|style|id)\s*=|type=['\"]hidden", m[0], re.I):
            yield m.start(), "raw", "check control styling and target size"
    interactive = re.search(r"<(?:button|input|textarea|select|a\b)|\bonClick\s*=|"
                            r"\b(?:button|input|select|textarea)\b\s*[{,:]|:hover", source, re.I)
    if interactive and not focus:
        yield interactive.start(), "focus", "verify keyboard focus, no focus-visible rule found"
    for m in matches(r"outline\s*:\s*(?:none|0)\b|outline-none\b"):
        yield m.start(), "focus", "verify replacement for removed outline"
    for m in matches(COPY):
        yield m.start(), "copy", "replace stock phrase or placeholder"
    for kind, pattern, limit in [
        ("shadows", r"box-shadow\s*:|\bshadow-(?:sm|md|lg|xl|2xl|\[)", 4),
        ("glass", r"backdrop-filter\s*:[^;{}]*blur|\bbackdrop-blur", 3),
    ]:
        hits = list(matches(pattern))
        if len(hits) >= limit:
            yield hits[0].start(), "depth", f"{len(hits)} uses of {kind}"
    for m in matches(r"box-shadow\s*:[^;}]+"):
        if re.sub(r"\([^)]*\)", "", m[0]).count(",") >= 2:
            yield m.start(), "depth", "three or more shadow layers"
    for m in matches(r"\btext-(?:gray|slate|neutral|zinc)-(?:100|200|300|400)\b|"
                     r"\bopacity\s*:\s*0?\.[0-4]\d*\b"):
        yield m.start(), "contrast", "check pale or translucent content"
    for block in matches(r"[^{}]+"):
        props = dict(re.findall(r"(?:^|[;\"'])\s*(color|background(?:-color)?)\s*:\s*("
                                + HEX + ")", block[0].lower()))
        if "color" not in props:
            continue
        fg = light(props["color"])
        bg = props.get("background-color", props.get("background"))
        if bg:
            lo, hi = sorted([fg, light(bg)])
            ratio = (hi + .05) / (lo + .05)
            if ratio < 4.5:
                yield block.start(), "contrast", f"{ratio:.3f}:1 check normal text"
        elif fg > .35:
            yield block.start(), "contrast", "verify backing for light ink"


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog="Exit 0 clean, 1 findings, 2 input error.")
    parser.add_argument("paths", type=Path, nargs="+", help="UTF-8 files or source directories")
    args = parser.parse_args()
    try:
        files = {p: p.read_text(encoding="utf-8") for arg in args.paths for p in sources(arg)}
        if not files:
            raise ValueError("no supported source files")
    except (OSError, ValueError) as error:
        parser.error(str(error))
    focus = any("focus-visible" in source.lower() for source in files.values())
    count = 0
    for path, source in files.items():
        seen = set()
        for pos, rule, message in sorted(inspect(source, focus)):
            line = source.count("\n", 0, pos) + 1
            if (line, rule, message) in seen:
                continue
            seen.add((line, rule, message))
            print(f"{path}:{line}: {rule}: {message}")
            count += 1
    print(f"{len(files)} files, {count} findings")
    return int(count > 0)


if __name__ == "__main__":
    sys.exit(main())

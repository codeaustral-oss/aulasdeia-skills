#!/usr/bin/env python3
"""Context pruning inventory"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

SKIP = {".git", "node_modules", "dist", "build", ".venv", "__pycache__"}


def scan(root, args, errors):
    def warn(error):
        errors.append(str(error))

    for base, dirs, names in os.walk(root, onerror=warn):
        folder = Path(base)
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not (folder / d).is_symlink())
        for name in sorted(names):
            path = folder / name
            rel = path.relative_to(root)
            if not wanted(rel, args) or path.is_symlink() or not path.is_file():
                continue
            try:
                raw = path.read_bytes()
                if b"\0" in raw:
                    continue
                lines = raw.decode("utf-8-sig").splitlines()
            except (OSError, UnicodeError) as error:
                errors.append(f"{rel}: {error}")
                continue
            yield rel.as_posix(), raw, lines


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository directory")
    parser.add_argument("--format", choices=("md", "json"), default="md")
    parser.add_argument("--top", type=int, default=25, help="ranked files to show (default %(default)s)")
    args = parser.parse_args()
    if not args.root.is_dir() or args.top < 1:
        parser.error("provide a directory and a positive --top")
    errors = []
    rows = analyze(scan(args.root, args, errors))
    rows.sort(key=lambda row: (-row["priority"], row["path"]))
    totals = {key: sum(row[key] for row in rows) for key in METRICS}
    totals["files"] = len(rows)
    report = dict(totals=totals, ranked=rows[:args.top], errors=errors)
    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=True))
    else:
        print("#", __doc__)
        print("\n" + " · ".join(f"{k}={v}" for k, v in totals.items()))
        for row in report["ranked"]:
            print("\n##", json.dumps(row["path"]))
            render(row)
        for error in errors:
            print("\nSkipped:", json.dumps(error))
    return int(bool(errors))


METRICS = ("bytes", "lines", "estimated_tokens", "mechanical", "overlaps")
RULES = {
    "commands": r"\b(?:always run|must run|commit message|before (?:committing|pushing)|pre-commit)\b",
    "imports": r"\b(?:never import|imports?|dependencies)\b",
    "format": r"\b(?:format with|indentation|spaces? per|formatter|line length)\b",
    "names": r"\b(?:naming convention|camelcase|snake_case|kebab-case|prefix|suffix)\b",
    "errors": r"\b(?:catch|throw|raise|exceptions?|error handling)\b",
    "constraints": r"\b(?:must use|never use|forbidden|disallow|ban(?:ned)?|do not use)\b",
}
PATTERNS = {key: re.compile(value, re.I) for key, value in RULES.items()}


def wanted(path, args):
    parts = tuple(p.lower() for p in path.parts)
    return (parts[-1] in {"agents.md", "claude.md", "gemini.md", "skill.md", ".cursorrules"}
            or any(p in {"docs", "specs", "references"} for p in parts[:-1])
            or any(parts[i:i+2] == (".cursor", "rules") for i in range(len(parts)-2)))


def analyze(files):
    rows = []
    seen = {}
    phrases = {}
    for path, raw, lines in files:
        matches, repeats = [], []
        large = len(lines) > 350 or len(raw) > 12 * 1024
        for number, line in enumerate(lines, 1):
            stripped = line.strip()
            if not stripped or stripped.startswith(("#", "---", "~~~", "'''", "|")):
                continue
            categories = [k for k, pattern in PATTERNS.items() if pattern.search(line)]
            if categories:
                matches.append(dict(line=number, categories=categories))
            words = tuple(re.findall(r"[\w.-]+", stripped.casefold()))
            if len(words) < 3 and not categories:
                continue
            here = f"{path}:{number}"
            if words in seen:
                repeats.append(dict(line=number, kind="normalized", first=seen[words]))
                continue
            seen[words] = here
            chunks = [words[i:i+8] for i in range(len(words)-7)]
            prior = next((phrases[c] for c in chunks if c in phrases), None)
            if prior:
                repeats.append(dict(line=number, kind="shared phrase", first=prior))
            for chunk in chunks:
                phrases.setdefault(chunk, here)
        tokens = len(raw) / 4
        rows.append(dict(path=path, bytes=len(raw), lines=len(lines), estimated_tokens=tokens,
                         large=large, mechanical=len(matches), overlaps=len(repeats),
                         candidates=matches, repeated=repeats,
                         priority=tokens + 1000 * large + 25 * len(matches) + 50 * len(repeats)))
    return rows


def render(row):
    print(" · ".join(f"{key}={row[key]}" for key in (*METRICS, "large", "priority")))
    for item in row["candidates"]:
        print(f"- L{item['line']} check {', '.join(item['categories'])}")
    for item in row["repeated"]:
        print(f"- L{item['line']} {item['kind']} with {item['first']}")


if __name__ == "__main__":
    sys.exit(main())

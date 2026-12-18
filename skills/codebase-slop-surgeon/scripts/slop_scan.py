#!/usr/bin/env python3
"""Simplification candidates"""
import argparse
import json
import os
import re
import sys
from collections import defaultdict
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
    parser.add_argument("--top", type=int, default=20, help="ranked files to show (default %(default)s)")
    parser.add_argument("--ext", default=".ts,.tsx,.js,.py,.go",
                        type=lambda s: {"." + v.strip().lower().lstrip(".") for v in s.split(",") if v.strip()},
                        help="comma-separated extensions (default %(default)s)")
    args = parser.parse_args()
    if not args.ext:
        parser.error("provide at least one extension")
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


METRICS = ("loc", "comments", "branches")
FUNCTION = re.compile(
    r"^\s*(?:(?:export|default|async|public|private|static)\s+)*"
    r"(?:(?:def|function|func)\s+(?:\([^)]*\)\s*)?([\w$]+)"
    r"|(?:const|let|var)\s+([\w$]+)\s*=\s*(?:async\s+)?(?:function\b|.*=>))")
BRANCH = re.compile(r"\b(?:if|for|while|case|catch|except|elif|switch|select)\b")
QUOTES = re.compile(r"""(["'`])(?:\\.|(?!\1).)*\1""")
MARK = re.compile(r"\b(?:TODO|FIXME|HACK)\b", re.I)


def wanted(path, args):
    return path.suffix.lower() in args.ext


def measure(path, lines):
    python = path.endswith((".py", ".pyi"))
    comments = branches = depth = peak = loc = 0
    functions, markers, flags, indents = [], [], [], []
    block = reexport = False
    for number, line in enumerate(lines, 1):
        code = QUOTES.sub("Q", line.expandtabs())
        if python:
            code, _, comment = code.partition("#")
        else:
            comment = ""
            if block:
                comment, end, code = code.partition("*/")
                block = not end
            while not block:
                match = re.search(r"//|/\*", code)
                if not match:
                    break
                head, tail = code[:match.start()], code[match.end():]
                if match.group() == "//":
                    comment += tail
                    code = head
                    break
                body, end, tail = tail.partition("*/")
                comment += body
                block = not end
                code = head + " " + tail
        if comment.strip():
            comments += 1
            if MARK.search(comment):
                markers.append(number)
        if not code.strip():
            continue
        loc += 1
        if re.match(r"^\s*export\s*(?:\*|\{).*\bfrom\b", code):
            reexport = True
        branches += len(BRANCH.findall(code))
        match = FUNCTION.match(code)
        if match:
            functions.append(next(g for g in match.groups() if g))
        if python:
            indent = len(code) - len(code.lstrip())
            while indents and indent <= indents[-1]:
                indents.pop()
            if code.rstrip().endswith(":"):
                indents.append(indent)
            depth = len(indents)
            peak = max(depth, peak)
        else:
            for brace in re.findall(r"[{}]", code):
                depth = max(0, depth + (1 if brace == "{" else -1))
                peak = max(depth, peak)
        if re.search(r"\b(?:catch|except)\b[^{}]*\{\s*\}|\bexcept\b.*:\s*pass\b", code):
            flags.append(f"empty handler L{number}")
    ratio = comments / max(1, sum(bool(line.strip()) for line in lines))
    if loc > 300:
        flags.append("oversized module" if loc <= 400 else "giant module")
    if peak >= 4:
        flags.append("deep nesting")
    if comments >= 3 and ratio >= .35:
        flags.append("comment heavy")
    if any(b - a <= 19 for a, b in zip(markers, markers[2:])):
        flags.append("marker cluster")
    if loc < 25 and (len(functions) == 1 or reexport):
        flags.append("possible tiny wrapper")
    if re.search(r"strategy|factory|repository|adapter", path, re.I):
        flags.append("review indirection")
    return dict(path=path, loc=loc, branches=branches, depth=peak, comments=comments,
                comment_ratio=round(ratio, 3), markers=markers, functions=functions, flags=flags)


def analyze(files):
    index = defaultdict(list)
    rows = []
    for path, _, lines in files:
        row = measure(path, lines)
        rows.append(row)
        for name in sorted(set(row["functions"])):
            index[name].append(path)
    for row in rows:
        row["duplicates"] = {name: index[name] for name in row.pop("functions")
                             if len(index[name]) > 1}
        if row["duplicates"]:
            row["flags"].append("repeated function names")
        row["priority"] = 1000 * len(row["flags"]) + min(row["loc"], 999)
    return rows


def render(row):
    print(" · ".join(f"{key}={row[key]}" for key in (*METRICS, "depth", "comment_ratio")))
    print("\n" + (", ".join(row["flags"]) or "No signals"))
    if row["markers"]:
        print("- Marker lines:", ", ".join(map(str, row["markers"])))
    for name, paths in row["duplicates"].items():
        print(f"- {name} also in", ", ".join(p for p in paths if p != row["path"]))


if __name__ == "__main__":
    sys.exit(main())

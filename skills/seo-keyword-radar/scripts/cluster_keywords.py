#!/usr/bin/env python3
"""Group keyword exports into deterministic intent pages and topic families."""
import argparse
import csv
import io
import json
import math
import re
import sys
import unicodedata

FIELDS = {
    "keyword": ("keyword", "keywords", "search term", "keyword text", "query"),
    "volume": ("volume", "avg monthly searches", "average monthly searches", "search volume"),
    "kd": ("kd", "keyword difficulty", "seo difficulty"),
    "cpc": ("cpc", "avg cpc", "average cpc", "cpc usd"),
}
RULES = [
    ("comparison", "vs versus compare comparison alternative competitor"),
    ("how-to", "how tutorial guide setup"),
    ("tool", "calculator generator converter checker estimator"),
    ("listicle", "best top list roundup"),
]
STOP = set("a an the for of to and on in with is my your by from".split())
MODIFIERS = set("pricing price cost buy cheap online free review".split())
for _, words in RULES:
    MODIFIERS.update(words.split())


def normalize(value):
    return " ".join(unicodedata.normalize("NFKC", value).casefold().split())


def stem(word):
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if len(word) > 3 and word.endswith("s") and not word.endswith(("ss", "us", "is")):
        return word[:-1]
    return word


def features(keyword):
    tokens = {stem(w) for w in re.findall(r"\w+\+*#?", normalize(keyword))}
    kind = next((k for k, words in RULES if tokens.intersection(words.split())), "landing")
    core = tokens - STOP - MODIFIERS
    return kind, core or tokens


def number(raw, field):
    value = normalize(raw)
    if value in {"", "-", "--", "—", "n/a", "na", "null", "unknown"}:
        return None
    value = re.sub(r"^[$€£]\s*", "", value)
    if field == "kd":
        value = value.removesuffix("%")
    if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", value):
        value = value.replace(",", "")
    if not re.fullmatch(r"\d+(\.\d+)?", value):
        raise ValueError(f"invalid {field} {raw!r}, use a single nonnegative number")
    result = float(value)
    if not math.isfinite(result) or (field == "kd" and result > 100):
        raise ValueError(f"{field} out of range")
    return int(result) if result.is_integer() else result


def rows(data):
    encoding = "utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
    lines = data.decode(encoding).splitlines(keepends=True)
    for index, line in enumerate(lines):
        for delimiter in ("\t", ",", ";"):
            header = next(csv.reader([line], delimiter=delimiter))
            names = [" ".join(re.findall(r"\w+", normalize(h))) for h in header]
            fields = {key: next((names.index(a) for a in aliases if a in names), None)
                      for key, aliases in FIELDS.items()}
            if fields["keyword"] is not None:
                break
        else:
            continue
        break
    else:
        raise ValueError("missing Keyword header")
    reader = csv.reader(io.StringIO("".join(lines[index+1:])), delimiter=delimiter, strict=True)
    for row in reader:
        if not any(cell.strip() for cell in row):
            continue
        try:
            if len(row) != len(header):
                raise ValueError(f"expected {len(header)} columns, found {len(row)}")
            item = {}
            for key, pos in fields.items():
                raw = row[pos].strip() if pos is not None else ""
                item[key] = " ".join(raw.split()) if key == "keyword" else number(raw, key)
            if not features(item["keyword"])[1]:
                raise ValueError("empty keyword")
            yield item
        except ValueError as exc:
            raise ValueError(f"line {index + 1 + reader.line_num}: {exc}") from exc


def priority(item):
    def metric(key, fallback=-1):
        return fallback if item[key] is None else item[key]
    return (-metric("volume"), -metric("cpc"), metric("kd", 101), normalize(item["keyword"]))


def select(data, args):
    unique = {}
    excluded = [normalize(t) for group in args.exclude for t in group.split(",") if t.strip()]
    for item in rows(data):
        key = normalize(item["keyword"])
        if any(term in key for term in excluded):
            continue
        if args.commercial and features(key)[0] == "how-to" and not re.search(
                r"\b(buy|hire|cost|pricing|price|software|service|tool|app|subscription)\b", key):
            continue
        if args.commercial and features(key)[0] == "landing" and not re.search(
                r"\b(buy|hire|cost|pricing|prices?|software|services?|tools?|apps?|subscriptions?|reviews?|demo|trial|plans?|saas|platforms?)\b", key):
            continue
        for field, bound, sign in (("kd", args.max_kd, 1), ("volume", args.max_vol, 1),
                                    ("volume", args.min_vol, -1)):
            if bound is None:
                continue
            value = item[field]
            if (value is None and not args.keep_unknown) or (value is not None and sign*value > sign*bound):
                break
        else:
            if key not in unique or priority(item) < priority(unique[key]):
                unique[key] = item
    return sorted(unique.values(), key=priority)


def group(items, threshold):
    pages, postings = [], {}
    for item in items:
        kind, tokens = features(item["keyword"])
        candidates = set()
        for token in tokens:
            candidates.update(postings.get((kind, token), ()))
        best, score = None, 0
        for idx in sorted(candidates):
            anchor = pages[idx]["tokens"]
            overlap = len(tokens & anchor) / len(tokens | anchor)
            if overlap >= threshold and overlap > score:
                best, score = idx, overlap
        if best is None:
            for token in tokens:
                postings.setdefault((kind, token), []).append(len(pages))
            pages.append(dict(primary=item, page_type=kind, tokens=tokens, variants=[]))
        else:
            pages[best]["variants"].append(item)

    # Prefer broad landing pages as family anchors. Never chain through a support.
    pillars = []
    pages.sort(key=lambda p: (p["page_type"] != "landing", len(p["tokens"]), priority(p["primary"])))
    for page in pages:
        core = page["tokens"]
        matches = [p for p in pillars if p["tokens"] <= core]
        parent = max(matches, key=lambda p: len(p["tokens"]), default=None)
        page["role"] = "support" if parent else "pillar"
        page["pillar"] = (parent or page)["primary"]["keyword"]
        if not parent:
            pillars.append(page)
    for page in pages:
        del page["tokens"]
    return pages


def markdown(pages):
    def escape(value):
        return "—" if value is None else str(value).replace("\\", "\\\\").replace("|", "\\|").replace("<", "&lt;")
    print("| Pillar | Role | Page type | Primary | Volume | KD | CPC | Variants |")
    print("|---|---|---|---|---:|---:|---:|---|")
    for page in pages:
        item = page["primary"]
        cells = [page["pillar"], page["role"], page["page_type"], item["keyword"],
                 item["volume"], item["kd"], item["cpc"],
                 ", ".join(v["keyword"] for v in page["variants"])]
        print("| " + " | ".join(map(escape, cells)) + " |")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", default="-", help="CSV or TSV file, default stdin (-)")
    parser.add_argument("--max-kd", type=float, help="inclusive difficulty ceiling (0–100)")
    parser.add_argument("--min-vol", type=float, help="inclusive monthly search floor")
    parser.add_argument("--max-vol", type=float, help="inclusive monthly search ceiling")
    parser.add_argument("--exclude", action="append", default=[], help="comma-separated substrings, repeatable")
    parser.add_argument("--commercial", action="store_true", help="require English commercial or evaluative cues")
    parser.add_argument("--keep-unknown", action="store_true", help="retain missing metrics under active bounds")
    parser.add_argument("--threshold", type=float, default=.6, help="minimum token Jaccard (default 0.6)")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()
    if not 0 < args.threshold <= 1:
        parser.error("threshold must be in (0,1]")
    if any(x is not None and (not math.isfinite(x) or x < 0)
           for x in (args.min_vol, args.max_vol, args.max_kd)):
        parser.error("bounds must be finite and nonnegative")
    if args.max_kd is not None and args.max_kd > 100:
        parser.error("max-kd must be at most 100")
    if args.min_vol is not None and args.max_vol is not None and args.min_vol > args.max_vol:
        parser.error("min-vol exceeds max-vol")
    try:
        if args.csv == "-":
            data = sys.stdin.buffer.read()
        else:
            with open(args.csv, "rb") as source:
                data = source.read()
        pages = group(select(data, args), args.threshold)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    if args.format == "json":
        print(json.dumps(pages, ensure_ascii=False, indent=2))
    else:
        markdown(pages)


if __name__ == "__main__":
    main()

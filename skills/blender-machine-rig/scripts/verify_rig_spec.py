#!/usr/bin/env python3
"""Check a rigid machine tree and declared swept lower bounds in metres."""
import argparse
import json
import math
import re
import sys
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def number(value):
    require(type(value) in (int, float) and math.isfinite(value), "expected finite number")
    return value


def validate(spec):
    floor = number(spec["plane_z"])
    gap = number(spec["clearance"])
    require(gap >= 0, "negative clearance")
    bones = spec["bones"]
    require(isinstance(bones, list) and bones, "expected bones array")
    parents = {}
    for b in bones:
        name, parent = b["name"], b["parent"]
        require(re.fullmatch(r"root|j_[a-z][a-z0-9_]*(?:\.[LR])?", name)
                and len(name) <= 63 and name not in parents, f"invalid or duplicate name {name}")
        parents[name] = parent
        contact = b.get("contact", False)
        require(type(contact) is bool, f"{name}: expected boolean contact")
        distance = number(b["min_z"]) - floor
        require(abs(distance) <= 1e-6 if contact else distance >= gap - 1e-9,
                f"{name}: plane clearance {distance:g} m")
        if name == "root":
            require(parent is None and b["type"] == "fixed"
                    and not {"axis", "limits", "offset"} & b.keys(), "expected fixed root")
            continue
        require(isinstance(parent, str), f"{name}: missing parent")
        require(b["type"] in ("revolute", "prismatic") and b["axis"] in ("X", "Y", "Z"),
                f"{name}: expected single X/Y/Z joint")
        offset = b["offset"]
        require(isinstance(offset, list) and len(offset) == 3
                and math.hypot(*map(number, offset)) > 1e-6, f"{name}: invalid pivot offset")
        limits = b["limits"]
        require(isinstance(limits, list) and len(limits) == 2, f"{name}: expected two stops")
        lo, hi = map(number, limits)
        require(lo <= 0 <= hi and lo < hi, f"{name}: stops must span rest and allow travel")
    require("root" in parents, "missing root")
    done = {"root"}
    for name in parents:
        chain = set()
        while name not in done:
            require(name in parents, f"unknown parent {name}")
            require(name not in chain, f"cycle at {name}")
            chain.add(name)
            name = parents[name]
        done.update(chain)
    return {"status": "PASS", "bones": len(done), "clearance_m": gap}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="JSON blueprint with plane_z, clearance, bones")
    args = parser.parse_args()
    try:
        print(json.dumps(validate(json.loads(args.file.read_text(encoding="utf8")))))
    except (OSError, TypeError, KeyError, ValueError, OverflowError, RecursionError) as error:
        sys.exit(f"FAIL: {error}")

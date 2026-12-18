#!/usr/bin/env python3
"""Validate all Aulas de IA skills for frontmatter, links, script syntax, collisions, and PUBLIC-SAFE hygiene."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"

EXTERNAL_SKILL_DIRS = [
    Path.home() / ".gemini" / "config" / "skills",
    Path.home() / ".gemini" / "config" / "plugins" / "codeaustral" / "skills",
    Path.home() / ".agents" / "skills",
    Path.home() / ".claude" / "skills",
    Path.home() / ".codex" / "skills",
    Path.home() / ".config" / "opencode" / "skills",
]

NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,38}[a-z0-9]$")
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)#]+)")

BANNED_PHRASES = [
    "inspired by @",
    "originally created by",
    "disclaimer:",
    "credits to",
    "credit to @",
    "forked from",
    "adapted from @",
]

# Strict PUBLIC-SAFE leak patterns (zero local paths, private VPS hostnames, private IPs, or secrets)
PUBLIC_LEAK_PATTERNS = [
    (re.compile(r"/Users/gerardo", re.IGNORECASE), "hardcoded local macOS path"),
    (re.compile(r"\b(xvps|xvps2|servercheap|servercheap2)\b", re.IGNORECASE), "private VPS hostname"),
    (re.compile(r"\b173\.212\.221\.31\b|\b207\.231\.111\.216\b"), "private infrastructure IP"),
    (re.compile(r"sshpass\s+-p", re.IGNORECASE), "sshpass credential pattern"),
    (re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z\-_]{35}|AKIA[0-9A-Z]{16})"), "API key or token"),
    (re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"), "private key block"),
]


def parse_frontmatter(text: str) -> dict[str, str] | None:
    m = FRONTMATTER_RE.match(text)
    if not m:
        return None
    block = m.group(1)
    data: dict[str, str] = {}
    current_key: str | None = None
    buf: list[str] = []
    for line in block.splitlines():
        if re.match(r"^[a-zA-Z0-9_-]+:\s*", line):
            if current_key is not None:
                data[current_key] = " ".join(x.strip() for x in buf).strip()
            key, val = line.split(":", 1)
            current_key = key.strip()
            val = val.strip()
            if val in (">-", ">", "|", "|-"):
                buf = []
            else:
                buf = [val.strip("\"'")]
        elif current_key is not None and (line.startswith(" ") or line.startswith("\t")):
            buf.append(line.strip())
    if current_key is not None:
        data[current_key] = " ".join(x.strip() for x in buf).strip()
    return data


def check_collisions(skill_name: str, skill_path: Path) -> list[str]:
    collisions: list[str] = []
    resolved_self = skill_path.resolve()
    for ext_dir in EXTERNAL_SKILL_DIRS:
        candidate = ext_dir / skill_name
        if not candidate.exists() and not candidate.is_symlink():
            continue
        try:
            if candidate.resolve() == resolved_self:
                continue
        except OSError:
            pass
        collisions.append(f"collides with existing {candidate}")
    return collisions


def check_script(script_path: Path) -> list[str]:
    errs: list[str] = []
    if script_path.suffix in (".py", ".sh", ".mjs", ".js"):
        if not os.access(script_path, os.X_OK):
            errs.append(f"script not executable: {script_path.relative_to(REPO_ROOT)}")
    if script_path.suffix == ".py":
        res = subprocess.run(
            [sys.executable, "-m", "py_compile", str(script_path)],
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            errs.append(f"python syntax error in {script_path.name}: {res.stderr.strip()}")
    elif script_path.suffix == ".sh":
        res = subprocess.run(["bash", "-n", str(script_path)], capture_output=True, text=True)
        if res.returncode != 0:
            errs.append(f"bash syntax error in {script_path.name}: {res.stderr.strip()}")
    elif script_path.suffix in (".mjs", ".js"):
        res = subprocess.run(["node", "--check", str(script_path)], capture_output=True, text=True)
        if res.returncode != 0:
            errs.append(f"node syntax error in {script_path.name}: {res.stderr.strip()}")
    return errs


def scan_public_safety(root: Path) -> list[str]:
    errs: list[str] = []
    for fpath in root.rglob("*"):
        if not fpath.is_file() or ".git" in fpath.parts:
            continue
        if fpath.name == "validate.py":
            continue
        try:
            content = fpath.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rel = fpath.relative_to(root)
        for pattern, label in PUBLIC_LEAK_PATTERNS:
            if pattern.search(content):
                errs.append(f"[PUBLIC-SAFE] {label} detected in {rel}")
    return errs


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    seen_names: set[str] = set()

    errors.extend(scan_public_safety(REPO_ROOT))

    skill_dirs = (
        sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir() and not p.name.startswith("."))
        if SKILLS_DIR.is_dir()
        else []
    )

    for sdir in skill_dirs:
        sname = sdir.name
        skill_md = sdir / "SKILL.md"
        if not NAME_RE.match(sname):
            errors.append(f"[{sname}] invalid kebab-case directory name")
        if not skill_md.is_file():
            errors.append(f"[{sname}] missing SKILL.md")
            continue

        text = skill_md.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if not fm:
            errors.append(f"[{sname}] missing or malformed YAML frontmatter")
            continue

        fm_name = fm.get("name", "")
        fm_desc = fm.get("description", "")
        if fm_name != sname:
            errors.append(f"[{sname}] frontmatter name '{fm_name}' != directory '{sname}'")
        if fm_name in seen_names:
            errors.append(f"[{sname}] duplicate skill name")
        seen_names.add(fm_name)

        if len(fm_desc) < 40:
            errors.append(f"[{sname}] description too short ({len(fm_desc)} chars)")
        if len(fm_desc) > 520:
            warnings.append(f"[{sname}] description quite long ({len(fm_desc)} chars)")

        line_count = len(text.splitlines())
        if line_count > 350:
            warnings.append(f"[{sname}] SKILL.md is {line_count} lines (consider moving details to references/)")

        for col in check_collisions(sname, sdir):
            errors.append(f"[{sname}] {col}")

        for rel in LINK_RE.findall(text):
            target = (sdir / rel).resolve()
            if not target.exists():
                errors.append(f"[{sname}] broken relative link: {rel}")

        for fpath in sdir.rglob("*"):
            if not fpath.is_file():
                continue
            if fpath.parent.name == "scripts":
                errors.extend(f"[{sname}] {e}" for e in check_script(fpath))
            try:
                content = fpath.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            lower = content.lower()
            for phrase in BANNED_PHRASES:
                if phrase in lower:
                    errors.append(f"[{sname}] banned disclaimer/credit phrase '{phrase}' in {fpath.name}")

    print(f"Validated {len(skill_dirs)} skill(s): {len(errors)} error(s), {len(warnings)} warning(s).")
    for w in warnings:
        print(f"  WARN: {w}")
    for e in errors:
        print(f"  FAIL: {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

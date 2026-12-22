#!/usr/bin/env python3
"""Regression tests for the editorial-poster-canvas offline exercise and CLI."""

from __future__ import annotations

import json
import re
import shlex
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "skills" / "editorial-poster-canvas"
SCRIPT = SKILL_DIR / "scripts" / "check_poster_contrast.py"
FIXTURES_DIR = SKILL_DIR / "fixtures"
EXPECTED_PATH = FIXTURES_DIR / "expected.json"


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=SKILL_DIR,
        capture_output=True,
        text=True,
    )


def wcag_contrast(fg: str, bg: str) -> float:
    def luminance(value: str) -> float:
        raw = value[1:]
        if len(raw) == 3:
            raw = "".join(ch * 2 for ch in raw)
        channels = [int(raw[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
        linear = [
            c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
            for c in channels
        ]
        return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]

    lo, hi = sorted((luminance(fg), luminance(bg)))
    return (hi + 0.05) / (lo + 0.05)


class EditorialPosterCanvasExerciseTest(unittest.TestCase):
    def test_fixtures_match_expected_json(self) -> None:
        manifest = json.loads(EXPECTED_PATH.read_text(encoding="utf-8"))
        self.assertEqual(manifest["script"], "scripts/check_poster_contrast.py")
        self.assertGreaterEqual(len(manifest["cases"]), 3)
        for case in manifest["cases"]:
            with self.subTest(case=case["name"]):
                result = subprocess.run(
                    [sys.executable, manifest["script"], *case["args"]],
                    cwd=SKILL_DIR,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(result.returncode, case["exit_code"], msg=result.stderr)
                self.assertEqual(result.stdout.splitlines(), case["stdout"])

    def test_documented_skill_commands_succeed(self) -> None:
        skill_md = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        commands = [
            line.strip()
            for line in skill_md.splitlines()
            if line.strip().startswith("python3 scripts/check_poster_contrast.py ")
        ]
        self.assertEqual(len(commands), 2)
        for command in commands:
            with self.subTest(command=command):
                argv = shlex.split(command)
                result = subprocess.run(
                    [sys.executable, *argv[1:]],
                    cwd=SKILL_DIR,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(result.returncode, 0, msg=result.stderr)

    def test_preflight_reference_examples_match_fixtures(self) -> None:
        preflight = (SKILL_DIR / "references" / "preflight.md").read_text(encoding="utf-8")
        svg_match = re.search(r"```svg\n(.*?)\n```", preflight, re.DOTALL)
        html_match = re.search(r"```html\n(.*?)\n```", preflight, re.DOTALL)
        self.assertIsNotNone(svg_match)
        self.assertIsNotNone(html_match)
        self.assertEqual(
            (FIXTURES_DIR / "proof.svg").read_text(encoding="utf-8").strip(),
            svg_match.group(1).strip(),
        )
        self.assertEqual(
            (FIXTURES_DIR / "proof.html").read_text(encoding="utf-8").strip(),
            html_match.group(1).strip(),
        )

    def test_wcag_and_threshold_boundaries(self) -> None:
        expected_pairs = [
            ("#111", "#fff"),
            ("#333", "#fff"),
            ("#222", "#fafafa"),
            ("#333", "#fafafa"),
            ("#777", "#888"),
            ("#777", "#fff"),
        ]
        for fg, bg in expected_pairs:
            with self.subTest(fg=fg, bg=bg), tempfile.TemporaryDirectory() as tmp:
                spec = Path(tmp) / "pair.html"
                spec.write_text(
                    f'<main data-poster="600 800">'
                    f'<h1 data-box="40 48 520 96" data-size="72" data-fg="{fg}" data-bg="{bg}">A</h1>'
                    f'<p data-box="40 680 360 42" data-size="20" data-fg="{bg}" data-bg="{fg}">B</p>'
                    f"</main>\n",
                    encoding="utf-8",
                )
                result = run_cli(str(spec))
                ratio_text = f"{wcag_contrast(fg, bg):.4f}:1"
                lines = result.stdout.splitlines()
                self.assertIn(ratio_text, lines[0])
                self.assertIn(ratio_text, lines[1])

        with tempfile.TemporaryDirectory() as tmp:
            # Bold 18.67px meets large text (3:1); 699 weight or 18.66px requires 4.5:1.
            bold_spec = Path(tmp) / "bold.html"
            bold_spec.write_text(
                '<main data-poster="600 800">\n'
                '  <p data-box="40 60 200 40" data-size="18.67" data-weight="700" data-fg="#767676" data-bg="#ffffff">A</p>\n'
                '  <p data-box="40 160 200 40" data-size="18.67" data-weight="699" data-fg="#777777" data-bg="#ffffff">B</p>\n'
                '  <p data-box="40 260 200 40" data-size="18.66" data-weight="700" data-fg="#777777" data-bg="#ffffff">C</p>\n'
                '  <p data-box="40 360 200 40" data-size="30" data-fg="#111111" data-bg="#ffffff">D</p>\n'
                "</main>\n",
                encoding="utf-8",
            )
            result = run_cli(str(bold_spec))
            self.assertEqual(result.returncode, 1)
            lines = result.stdout.splitlines()
            self.assertIn("required 3 PASS", lines[0])
            self.assertIn("required 4.5 FAIL contrast", lines[1])
            self.assertIn("required 4.5 FAIL contrast", lines[2])

            single_tier = Path(tmp) / "single.html"
            single_tier.write_text(
                '<main data-poster="600 800">\n'
                '  <p data-box="40 60 200 40" data-size="24" data-fg="#111" data-bg="#fff">A</p>\n'
                '  <p data-box="40 160 200 40" data-size="24" data-fg="#111" data-bg="#fff">B</p>\n'
                "</main>\n",
                encoding="utf-8",
            )
            single_result = run_cli(str(single_tier))
            self.assertEqual(single_result.returncode, 1)
            self.assertIn("FAIL scale needs at least two sizes", single_result.stdout)

            # Short hex (#111/#fff) matches expanded hex (#111111/#ffffff).
            short_hex = Path(tmp) / "short.html"
            long_hex = Path(tmp) / "long.html"
            short_hex.write_text(
                '<main data-poster="600 800">\n'
                '  <h1 data-box="40 60 200 60" data-size="48" data-fg="#111" data-bg="#fff">A</h1>\n'
                '  <p data-box="40 680 200 40" data-size="20" data-fg="#333" data-bg="#fff">B</p>\n'
                "</main>\n",
                encoding="utf-8",
            )
            long_hex.write_text(
                short_hex.read_text(encoding="utf-8")
                .replace('"#111"', '"#111111"')
                .replace('"#333"', '"#333333"')
                .replace('"#fff"', '"#ffffff"'),
                encoding="utf-8",
            )
            r_short = run_cli(str(short_hex))
            r_long = run_cli(str(long_hex))
            self.assertEqual(r_short.returncode, 0)
            self.assertEqual(r_short.stdout, r_long.stdout)

    def test_invalid_inputs_exit_two(self) -> None:
        self.assertEqual(run_cli("fixtures/does-not-exist.svg").returncode, 2)
        self.assertEqual(run_cli("fixtures/proof.svg", "--margin", "0.5").returncode, 2)
        self.assertEqual(run_cli("fixtures/proof.svg", "--ratio", "1").returncode, 2)
        with tempfile.TemporaryDirectory() as tmp:
            dup = Path(tmp) / "dup.html"
            dup.write_text(
                '<main data-poster="600 800"><section data-poster="600 800"></section></main>',
                encoding="utf-8",
            )
            self.assertEqual(run_cli(str(dup)).returncode, 2)

            bad_hex = Path(tmp) / "bad.html"
            bad_hex.write_text(
                '<main data-poster="600 800">'
                '<p data-box="40 60 200 40" data-size="24" data-fg="black" data-bg="#fff">A</p>'
                "</main>",
                encoding="utf-8",
            )
            self.assertEqual(run_cli(str(bad_hex)).returncode, 2)


if __name__ == "__main__":
    unittest.main()

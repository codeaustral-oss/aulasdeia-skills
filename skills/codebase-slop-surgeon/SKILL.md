---
name: codebase-slop-surgeon
description: "Simplify overbuilt or AI-generated code on a dedicated branch. Scan for dead layers, wrappers and nested control flow, tighten types in five atomic cuts, and verify behavior with baseline metrics and full tests after every commit."
---

# Codebase slop surgeon

Use for a bounded simplification pass over a working system.
Aim for a 2–4× reduction in demonstrably redundant code where feasible.
Preserve every observable behavior and all existing test coverage.
Stop cutting when the next deletion would hide a decision or weaken a contract.

## 1. Create the branch and establish a baseline

Name the scope in terms of a user-visible capability or package.
Record excluded paths and freeze the intended behavior.
Inspect repository instructions, tracked changes and untracked files together.

```sh
git status --short --branch
git rev-parse HEAD
git branch --show-current
```

Protect existing work. Use a clean isolated checkout if changes overlap.
Create a dedicated branch named `refactor/slop-diet-<scope>`.
Use a new scope if the branch already exists. Never reset someone else's work.

```sh
git switch -c refactor/slop-diet-orders && git rev-parse HEAD
```

Keep features, dependency upgrades and unrelated formatting out of this series.
Record the compiler, runtime, lockfile and build profile.
Identify the actual build, typecheck, lint and full test commands from CI.
Run all four before editing. Save exit codes, counts and durations.
If a baseline fails, isolate the failure and resolve it separately before cutting.

Run the [scanner](./scripts/slop_scan.py) from the skill directory.
Set REPO to the clean target checkout. Keep reports outside scanned paths.

```sh
./scripts/slop_scan.py --root "${REPO:-.}" --top 20 --format md
./scripts/slop_scan.py --root "${REPO:-.}" --ext .ts,.tsx,.js,.py,.go --format json
```

Record the same measurement scope before and after every cut.

| Metric | Definition |
| --- | --- |
| Files | Source files matched by the fixed extension list |
| LOC | Nonblank lines with code under scanner comment rules |
| Branches | Lexical branch keywords, a complexity proxy |
| Complexity | Per-function maximum from the project's analyzer |
| Bundle | Bytes of identical production entry points and compression |
| Tests | Passed, failed, skipped, duration and fixture seed |

For exact physical lines and bytes, freeze a tracked-file selection.
Run this example at the repository root for a single package.

```sh
python3 - <<'PY'
import os
import subprocess
from pathlib import Path
names = subprocess.check_output(["git", "ls-files", "-z", "--", "src"]).split(b"\0")
paths = [Path(os.fsdecode(n)) for n in names if n]
files = [p for p in paths if p.suffix in {".ts", ".tsx", ".js", ".py", ".go"}
         and not p.is_symlink()]
print(len(files), sum(len(p.read_bytes().splitlines()) for p in files),
      sum(p.stat().st_size for p in files))
PY
```

Record physical lines separately from scanner LOC.
Include generated outputs only in a separate bundle measurement.
Mark inapplicable metrics explicitly. Never substitute zero for missing data.

## 2. Investigate ranked candidates

The scanner reads UTF-8 files and skips symlinks, binaries, .git,
node_modules, dist, build, .venv and Python cache directories.
Totals include all scanned files. The top limit affects displayed rows only.
Each signal contributes 1,000 points and LOC contributes up to 999.
Review errors and compare the scanned scope with tracked paths.

| Signal | Next check |
| --- | --- |
| Over 300 LOC | Locate independent reasons for change |
| Over 400 LOC | Trace responsibilities and coupling |
| Depth at least four | Identify nested decisions versus object literals |
| At least three comment lines and 35% density | Separate rationale from narration |
| Three TODO, FIXME or HACK lines within twenty lines | Check issue history |
| Same function name in multiple files | Compare invariants and callers |
| Under 25 LOC with one recognized function | Inspect for a forwarding body |
| Factory, strategy, adapter or repository path | Count live implementations |
| Empty inline handler | Verify the documented failure policy |

Brace depth includes functions and data literals.
Python depth counts colon-ended blocks by indentation.
Function detection covers common named declarations and assigned arrows.
Multiline strings, decorators, methods and complex comments can skew results.
Use compiler diagnostics, language tooling and call graphs to confirm findings.

Batch searches for imports, exports, aliases, registration and test fixtures.
Check dynamic loads, dependency injection, reflection and external consumers.
Trace exception paths and defensive checks back to input boundaries.
Inspect generated clients and serialization before deleting unused properties.
Look for comments that merely repeat each assignment.

Write one candidate record per change.

```text
Symbol    OrderAdapter.load
Evidence  One caller, forwards arguments and result unchanged
Risk      Caller may replace adapter in integration tests
Probe     Compare call count, identity, exception and cancellation
Rollback  Revert the isolated adapter commit
```

Prioritize evidence strength and reversibility over raw size.
Use the [worked patterns](./references/simplification-patterns.md) for examples.

## 3. Freeze behavior at risky seams

Characterize current outputs before rewriting a poorly tested path.
Cover normal input, missing data, boundary values and dependency failure.
Compare ordering, side effects, emitted events and resource cleanup.
For asynchronous work, check cancellation, retry count and timeout behavior.
For APIs, preserve status, headers, field presence and error shape.
Run characterization tests against the unchanged implementation first.
Commit test additions separately and apply the same verification gate.

## 4. Make five cuts in order

Keep each commit independently reversible.
Use multiple small commits inside a cut when risks are independent.
Skip a cut when it has no proven candidates.
Apply the verification gate after every commit before starting another.

### Cut 1 — Remove dead paths

Start with compiler-confirmed unused locals and private functions.
Check initializers for side effects before deleting bindings.
Remove unused props through the caller chain.
Retire obsolete flags only after verifying every supported configuration.
Check persisted old values and rollback compatibility.
Remove impossible fallbacks only when a validated boundary proves the state.
Keep public exports with unknown downstream callers pending evidence.

### Cut 2 — Inline single-use layers

Follow each wrapper from caller to concrete implementation.
Compare argument order, default values, return identity and exception mapping.
Inline pass-through services, hooks and DTO copies with no behavior.
Preserve hook ordering and subscription lifetime.
Keep boundaries that own authorization, transactions, retries or caching.
Remove unused registration and imports in the same change.
Verify the caller still exercises the same dependency exactly once.

### Cut 3 — Flatten control flow

Write the truth table before moving any branch.
Order early returns to preserve short-circuit evaluation and error priority.
Use a lookup table only for pure key-to-value dispatch.
Replace isLoading, isError and hasData with a tagged union.
Represent stale data during refresh explicitly when the UI supports it.
Require exhaustive handling and reject malformed input at the boundary.
Test all reachable transitions, including reset and late results.

### Cut 4 — Consolidate genuine duplication

Apply the Rule of Three. Compare three independent occurrences side by side.
Describe the invariant without mentioning any one caller.
Check units, rounding, error handling, ownership and release cadence.
Extract a small pure function when the three must change together.
Prefer ten clear local lines over a shared helper with mode switches.
Keep coincidental similarity local when product policies can diverge.
Retain caller-specific tests even after sharing implementation.

### Cut 5 — Prevent recurrence

Enable strict checks incrementally where the baseline can pass.
Use noUnusedLocals, noUncheckedIndexedAccess and exhaustive switch checks.
Cap cyclomatic complexity and nesting depth in the existing linter.
Exercise each check with one failing fixture and a valid neighbor.
Avoid broad suppressions and unchecked casts to satisfy new diagnostics.
Add this single invariant to the applicable AGENTS.md when in scope.

> Simplicity first: minimum code; every abstraction must earn its indirection

## 5. Verify every commit

Review the staged diff for hidden behavior changes and unrelated churn.
Run focused probes before committing. Stage only intended paths.
After each commit run typecheck, lint and the full test suite.
Record the commit ID, commands, exit codes and test counts together.
Require 100% green results and investigate new skips or missing tests.
Compare the same inputs and outputs with the baseline.
Rebuild after build-sensitive changes and at the final gate.

If a probe fails, stop the series and isolate the smallest failing input.
Repair the cut or revert its isolated commit and rerun all gates.
Never update snapshots merely to accept a behavioral difference.
Treat a new performance regression as a reason to investigate the cut.

## 6. Deliver the scorecard

Rerun the scan with the identical root scope, filters and tool version.
Compare the final branch against the recorded base revision.
Report both absolute delta and reduction factor for the chosen scope.
Compute delta as after minus before and factor as before divided by after.
For complete removal write “removed” instead of dividing by zero.

| Metric | Before | After | Delta |
| --- | ---: | ---: | ---: |
| Source LOC | 480 | 210 | −270 |
| Files | 12 | 7 | −5 |
| Branch keywords | 38 | 24 | −14 |
| Maximum complexity | 14 | 8 | −6 |
| Bundle bytes | 24000 | 21800 | −2200 |
| Tests passed | 96/96 | 100/100 | +4 |

Replace example values with measured results and explain changes in test count.
List retained abstractions with the behavior each protects.
Include unresolved risks, skipped cuts and the rollback commit for each change.
Report any missed target plainly. Keep the branch ready for review.

---
Canonical reference: [PT](https://aulasdeia.com/skills/codebase-slop-surgeon) · [ES](https://aulasdeia.com/es/skills/codebase-slop-surgeon)

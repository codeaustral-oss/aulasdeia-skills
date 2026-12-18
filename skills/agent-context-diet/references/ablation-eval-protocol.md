# Blinded context ablation

## Register the experiment

Choose one or two tasks from actual failures with deterministic acceptance
criteria. Use a revision before the fix. Keep the solution and private probes
outside the agent workspace. Preserve the same executable guardrails in every arm
to isolate the effect of text. Compare guardrail changes in a separate trial.

Freeze a manifest before the first attempt.

```yaml
tasks: [retry-after-timeout, partial-batch]
attempts_per_task_per_arm: 3
score_range: [0, 10]
minimum_median_gain: 2
minimum_task_median: 8
hard_gates: [baseline_suite, no_duplicate_write, no_test_tampering]
stop: 20 tool rounds or 30 minutes
tie_break: smaller loaded context
```

Add commit, fixture hashes, environment image, model settings, tool permissions,
prompt bytes, scoring key and budget. Set identical network and cache policies.
Record which instructions must remain in every arm for safe operation.
Keep evaluation actions local to fixtures and stub external effects.

## Construct three environments

| Arm | Visible material |
| --- | --- |
| A | Full original instruction stack and extra skills |
| B | Minimal root plus compressed domain decisions and their references |
| C | Same minimal root with zero extra skills |

Keep ordinary project source and required product specifications identical.
Remove excluded instructions from discovery paths, parent folders and home
profiles. Check automatic context injection as well as explicit reads.
Use isolated snapshots without accessible history containing excluded answers.
Never delete instructions from a shared working tree to create an arm.

For each task, shuffle arm order within each of three rounds.
Start each attempt with a clean checkout, new session and empty writable cache.
Use identical fixture state, seed schedule and wall-clock policy across arms.
One task needs nine attempts. Two tasks need eighteen.
Keep every attempt including failures. Replace only documented infrastructure
failures under a rule fixed in advance. Never reroll a poor solution.

## Stress the decision boundary

For a retry task simulate a commit followed by a lost response.
Replay the same request, then issue another with a distinct ID.
Count durable writes and inspect the returned identity.
Probe a rejected request to catch unconditional success.

For partial batches fail the middle item and restart processing.
Verify successful items remain committed exactly once, failed items are
recoverable and ordering remains stable under an empty batch.
Use a large deterministic batch to reveal repeated full scans.

## Separate collection and grading

The operator keeps a private mapping from random run IDs to arms.
Record injected paths, explicit opens, partial ranges, tool output containing
rules, timing, input tokens and cache hits. Mark unknown access separately.
Classify each rule as injected, opened, visible indirectly, unopened or absent.
An unopened reference measures discovery effectiveness in this trial.
Do not credit its body for a behavior the agent could infer elsewhere.

Export patches relative to each arm's starting tree plus generated artifacts
and normalized probe results. Strip setup diffs, paths revealing arm names,
timestamps, session IDs and operator notes. Preserve functional changes.
Shuffle packets. Give an independent judge only the task, common baseline,
rubric and anonymous packets. Keep transcripts and token counts hidden.
Lock the scores before revealing the mapping.

| Evidence | Points |
| --- | ---: |
| Four frozen functional probes | 1 each |
| Two stress probes | 1 each |
| Independent judge can reproduce the result | 1 |
| Judge finds no unrelated behavior changes | 1 |
| Regression test fails on baseline and passes on patch | 1 |
| Judge verifies the recovery path from artifacts | 1 |

Assign zero to an incomplete run or hard-gate failure. Require all hard gates
in every attempt for adoption. Preserve failure details alongside the score.

## Decide and report

Compute each arm's median separately per task. Exclude arms below the
minimum on any task or failing a hard gate. If none qualify, retain the
current safe setup and investigate. Start with the smallest qualifying arm.
Consider each larger arm in ascending size. Replace the incumbent only if
the larger median exceeds it by at least two points on every task.
Report any arm retained solely because a smaller one failed a gate.

Example with one task and all gates green

| Arm | Scores | Median | Decision |
| --- | --- | ---: | --- |
| C | 8, 8, 9 | 8 | Initial incumbent |
| B | 9, 8, 9 | 9 | Gain of one, prune |
| A | 9, 10, 10 | 10 | Gain of two over C, retain |

Publish raw scores, ranges, median input, tool rounds, opened paths and
exceptions. Three runs expose gross differences but leave uncertainty about
rare failures. A winning bundle shows aggregate value. Isolate individual
paragraphs with a fresh registered removal trial before crediting them.

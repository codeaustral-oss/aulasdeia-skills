---
name: agent-context-diet
description: "Audit and compress agent instructions, Cursor rules, skills and specs. Move mechanical prose into executable checks, batch tool calls, distill expert judgment and measure the value of retained context with blinded ablations."
---

# Agent context diet

Use when instructions grow faster than the project, agents reread the same
files, or an expert wants a domain skill built from real decisions.

Deliver a ranked inventory, a disposition for each rule, verified checks,
a smaller instruction set and a measured comparison against a minimal setup.

## 1. Establish what loads

Record the revision, client, model, working directory and task class.
Identify the root and nested rules active for each touched path.
Inspect discovery settings, glob filters and explicitly loaded skills.
Separate always-loaded text from material opened only for a particular task.

Run the [inventory helper](./scripts/context_audit.py) from this skill directory.
Set REPO to the target directory or use the default for the current directory.

```sh
./scripts/context_audit.py --root "${REPO:-.}" --format md --top 25
./scripts/context_audit.py --root "${REPO:-.}" --format json --top 10000
```

The scan includes nested AGENTS.md, CLAUDE.md, GEMINI.md and SKILL.md,
legacy .cursorrules, .cursor/rules trees, docs, specs and references.
It skips symlinks, NUL-bearing binaries and common dependency and build trees.
Review errors before claiming complete coverage. Use UTF-8 inputs.
Add externally injected policies and custom locations to the ledger manually.

Read the report as follows.

- Bytes count the original file including line endings.
- Lines count logical lines including an unterminated final line.
- Estimated tokens equal bytes divided by four. Use billed counts for cost.
- Large means over 350 lines or over 12 KiB.
- Priority adds 1,000 for size, 25 per mechanical hit and 50 per repeat
  to estimated tokens. Totals cover all files regardless of the display limit.
- Normalized matches ignore case and some punctuation.
- Shared phrases contain eight consecutive matching words.
- A repeated line points back to its first occurrence.
- Short rules and paraphrases can escape detection. Inspect nearby exceptions.
- A quoted example may match a rule pattern. Check its grammatical role.

Map each candidate to a scope, owner and actual loading event.

| Path and lines | Trigger | Tokens | Decision | Proof |
| --- | --- | ---: | --- | --- |
| AGENTS.md 8–19 | Every task | 160 | Delete tree | Directory search |
| docs/api.md 40 | API change | 22 | Convert | Invalid payload test |
| CLAUDE.md 6 | Release | 30 | Keep scoped | Recovery drill |

Estimate repeated exposure by summing tokens across observed injections.
Track cached input separately when the client reports it.
Prioritize a small rule injected every turn over a large unopened appendix
when the repeated rule costs more across a representative session.

## 2. Resolve conflicts before pruning

Read both sides of a match with their enclosing headings.
Compare action, scope, exception, precedence and consequence.
Check whether different clients discover the proposed common source.
Retain a thin pointer only if that client can follow it at the required time.

For example, “retry writes” and “never retry writes without a request ID”
may share a paragraph. Preserve the condition that prevents double billing.
Escalate unresolved policy conflicts with the two locations and impact.
Keep access controls and destructive-action boundaries active throughout.

## 3. Assign exactly one bucket per instruction

Split compound paragraphs into independent claims before deciding.

### Delete immediately

Remove verified restatements of observable code.

- Replace copied directory trees with targeted discovery at task time.
- Delete interface walkthroughs recoverable from exported types.
- Drop command catalogs duplicated by the current task runner.
- Remove generic advice such as “write maintainable code.”
- Remove historical prose once its only remaining constraint has a test.

Check that the discoverable source exists in a clean checkout.
Preserve a locator if finding it requires knowledge outside the repo.
Keep specifications that define intended behavior missing from the code.

### Convert, prove, then delete

Choose the cheapest check that sees the whole failure.

| Claim | Enforcement | Negative fixture |
| --- | --- | --- |
| Only two modes | TypeScript union or Python Literal plus strict check | Third mode |
| Payload needs an ID | JSON Schema required field | Missing ID |
| UI cannot import storage | ESLint restricted imports | Alias path |
| Stable names | Ruff naming rules or custom lint | Misnamed public class |
| Uniform formatting | Biome check or formatter hook | Misindented fixture |
| Exceptions propagate | Integration test | Failed dependency |
| Commit subject has scope | Commit hook and CI check | Missing scope |

Implement the rule in the existing toolchain.
Run a violating fixture and verify the specific diagnostic.
Run a valid neighbor to catch overbroad enforcement.
Confirm the check runs in the normal merge path from a clean checkout.
Remove the redundant sentence only after both probes pass as expected.
Keep a short recovery instruction if the diagnostic lacks a remedy.

For runtime data, validate at the boundary before narrowing types.
For example, a typed enum alone cannot reject an unknown wire value.
For generated files, fix the generator or enforce its output contract.
For bypassable hooks, repeat the check in CI.

### Keep a compressed decision

Retain only a fact that changes a plausible action.

1. Overturn a default when the normal choice fails here.
2. Deepen a default with the exact boundary where it stops working.
3. Add a heuristic that resolves two otherwise defensible choices.

Write one trigger, action and observable reason per line.
Move rare recovery details to a linked reference near the affected subsystem.
Preserve exact units, ordering, exceptions and rollback conditions.

Example retained line

> After a write timeout, look up the request ID before retrying.
> The remote commit may have completed before the response was lost.

## 4. Distill expert judgment

Collect two matched cases with different outcomes and one near miss.
Ask what the expert saw before deciding, which option looked attractive,
and which new observation would have reversed the choice.
Separate evidence available at decision time from hindsight.

Build a small decision table.

| Signal | Default | Expert action | Reversal |
| --- | --- | --- | --- |
| Lag after deploy | Roll back | Check queue age by shard | All shards regress |
| One shard ages | Add workers | Inspect hot partition | Load is uniform |

Test the mental model against a withheld case.
If a capable agent already chooses correctly for the same reason,
discard the tutorial and keep only the missed distinction.
If the expert cannot name a reversal, seek a counterexample.
Separate observed invariants from uncertain preferences.
Use a short example only where it prevents a specific misclassification.

## 5. Reduce tool traffic

Start with a working budget of 100 lines and 1,000 estimated tokens per root.
Use the tighter limit and record justified exceptions.
Count all roots that load together. Move rare instructions behind triggers.

Target roughly 40% lower session input on comparable tasks.
Measure the baseline before treating that target as achievable.

- Batch all independent searches and reads in the same turn.
- Read complete relevant files when they fit. Otherwise include headers
  and substantial ranges around every edit site.
- Send independent edits as one patch or a single scripted transformation.
- Use one CLI pass for bulk classification, migration or aggregation.
- Chain dependent commands with && and independent checks with ;.
- Capture each exit status when chaining independent checks.
- Wait for dependencies before using generated paths or shared outputs.
- Avoid parallel writes to the same file or competing build caches.
- Reopen only changed ranges unless an unexpected result invalidates context.

For a rename, search definitions, consumers and tests together.
Patch all three groups, then check unresolved uses and run relevant probes.
Return counts and focused failures instead of replaying full logs.

Measure reduction as 100 × (baseline input − revised input) / baseline input.
Report turns, tool calls, cached tokens, retries and test results alongside it.
Use equal task sets and stop conditions. Mark missing telemetry unknown.

## 6. Prove the retained text earns its cost

Follow the [blinded evaluation protocol](./references/ablation-eval-protocol.md).
Freeze tasks, thresholds and scoring before seeing any output.
Compare full, domain-only and minimal conditions in fresh environments.
Run three independent attempts per task per condition.
Inspect access records for unopened references and accidental leakage.
Blind the judge to condition labels and randomize artifact order.
Prefer the smallest passing set unless added text clears the registered margin.

If a skill never loads, test routing separately before rewriting its content.
If checks catch every violation, try removing the corresponding reminder.
Keep a required operational boundary even when a small sample misses its risk.

## 7. Hand off

Report the revision and exact paths examined.
List deleted lines, replacement checks, retained decisions and residual risks.
Show before and after root sizes separately from optional reference sizes.
Include the measured session reduction and quality results by task.
State which conclusions remain untested and how to restore prior instructions.
Verify every remaining link from its containing directory.
Rerun the inventory after edits and explain any oversized file left in place.

---
Canonical reference: [PT](https://aulasdeia.com/skills/agent-context-diet) · [ES](https://aulasdeia.com/es/skills/agent-context-diet)

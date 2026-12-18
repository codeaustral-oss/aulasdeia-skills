---
name: growth-marketing-ops
description: "Run growth operations for SaaS, indie apps and digital products. Use for homepage compression, buyer trust, pricing and paywalls, competitor analysis, App Store launches, creative kill decisions and controlled conversion experiments."
---

# Growth marketing operations

Start with the buyer decision that is failing.
Use the [growth playbooks](./references/growth-playbooks.md) for worksheets and calculations.
For a focused assignment, load context and run only the matching sections.

## Locate the constraint

Map the shortest path from discovery to retained value.
Define one event per transition and a common cohort clock.
Keep store users, web visitors and paying accounts in separate denominators.

| Observation | Investigate first | Check before deciding |
|---|---|---|
| Impressions without taps | Search relevance or creative | Placement and locale |
| Taps without starts | Promise continuity | Slow loads and broken deep links |
| Starts without value | Setup burden | Permissions and blank states |
| Value without checkout | Packaging and trust | Eligibility and price display |
| Checkout without payment | Transaction errors | Provider response and retries |
| Payments followed by refunds | Expectation mismatch | Renewal and support reasons |

Count unique eligible units entering and completing each step.
Wait for the same outcome window across cohorts.
Estimate recoverable paid accounts using a plausible step improvement and downstream rates.
Rank by expected contribution, evidence strength and implementation effort.
Fix reproducible defects before testing persuasion.

## Maintain product memory

Read `.agents/product-marketing.md` in the product workspace before drafting.
Create or merge it when edits are in scope. Otherwise return a proposed patch.
Preserve existing decisions and label contradictions by date.
Use this structure.

```md
# Product marketing
## ICP
Segment / buyer / user / budget owner / excluded use cases
Trigger / job / current workaround / switching cost / buying horizon
## Voice of Customer
Quote ID | exact phrase | source pointer | date | segment | permission
## Proof inventory
Proof ID | claim | artifact | denominator | period | limits | expiry
## Offer
Outcome / mechanism / first value event / price / renewal / alternatives
## Copy constraints
Banned phrases / unsupported claims / required terms
## Experiment Learnings
ID | dates | audience | change | evidence | decision | enforceable rule | review
```

Pull raw phrases from reviews, call transcripts and churn tickets.
Remove identifiers and mark redactions. Keep paraphrases outside quote fields.
Separate internal research permission from permission to publish.
Record conflicting language across buyers and end users.
Prefer repeated independent accounts over repeated mentions by one speaker.
Mark assumptions explicitly when the source set is empty.

Ban “it's not X, it's Y”, “supercharge”, “unlock” and “game-changer”.
Scan straight and curly apostrophes and capitalization variants.
Replace each tell with an observable action and its result.
Check every proposed asset against active ledger rules before presenting it.
Every ad killed in <14 days must add a scoped, testable prevention rule.
Block repeats until the rule's release condition is documented.

## Compress the homepage

Freeze a baseline at one locale and viewport.
Count visible marketing words including CTA labels and repeated offers.
Track legal text and navigation separately on both versions.
Inventory every objection before deleting a sentence.

| Buyer question | Keep visible | Move detail to |
|---|---|---|
| Is this for me? | Job and audience | Example workflow |
| Will it work? | Real output | Reproducible demo |
| What will it cost? | Price basis | Plan comparison |
| Can I leave? | Cancellation route | Export instructions |
| Can I trust it? | Specific safeguard | Supporting policy |

Add product-specific objections from lost deals and support.
Assign each an ID, old location, shortest supported answer and new location.
Merge duplicates by meaning. Preserve exceptions that change the purchase.
Cut throat clearing, redundant section labels and speculative benefits first.
Use one outcome headline, one mechanism line and one primary action.
Show a real artifact beside the strongest claim.
Label the CTA with the immediate next step and any commitment.

Target at most half the original marketing words.
Report old count, new count and percentage removed.
Require complete objection coverage and accessible evidence for material claims.
If the target conflicts with accuracy, flag the remaining overage and exact reason.
Run the skeptical buyer worksheet on the final version.

### Three-second check

Render a 390px-wide mobile viewport with normal font scaling.
Capture the first screen after a cold load including consent overlays.
Show it for three seconds to five unfamiliar target buyers individually.
Hide it and ask what it does, for whom and what happens next.
Score unaided answers against an answer key written before testing.
Use four of five correct on all three as a qualitative release target.
Record actual responses and the most common wrong interpretation.
Without participants, report an inspection and leave comprehension unverified.

### Replace passive downloads

Turn a generic PDF into a two-minute decision tool.
Choose one question the buyer already computes manually.
For a time calculator, ask for tasks per week and minutes saved per task.
Show weekly hours as tasks × minutes / 60 with editable assumptions.
Handle zero, missing, negative and extreme values explicitly.
Reveal the result before requesting email.
Offer a prefilled next step and a copyable result.
Time a first run and measure completions and qualified starts separately.

## Engineer trust and price comprehension

Treat perceived craft as a possible influence on trust and willingness to pay.
Trace an AI-template-looking surface to a concrete doubt.
Generic mockups make it hard to judge output quality.
Inconsistent prices make it hard to predict the bill.
Decorative badges without evidence make verification harder.

Replace stock dashboards with a realistic input, intermediate state and output.
Use consistent currency, typography, spacing and button states.
Show the provider identity, support route and actual cancellation controls.
Pair sensitive permissions with the action that needs them.
Test loading, empty, error, success and recovery states.
Measure trust changes with comprehension and paid conversion.

### Choose a billing model

Map ongoing service cost and repeat value by cohort.
For recurring monitoring or collaboration, explain what continues each month.
For a finite export or offline utility, evaluate a one-time purchase.
Define included upgrades, support and any usage limits.
Model heavy usage and refunds before promising lifetime access.
Compare net contribution over the same horizon for both models.

Use a real comparable plan as the anchor.
Show monthly charge and annual total together.
Compute savings as 1 − annual total / (12 × monthly price).
Display annual equivalent per month alongside the actual debit.
Keep seat count, tax treatment and feature bundle comparable.
Remove fictitious reference prices and false countdowns.

### Trial and checkout

Let buyers experience a representative result before optional setup.
State trial length, payment requirement, first charge date and renewal amount.
Show what happens to saved work after expiry.
Remove redundant fields and preserve entries after a recoverable error.
Test small screens with keyboard open, zoom and screen readers.
Exercise decline, timeout, double tap, pending receipt and restore in a sandbox.
Verify a single entitlement and a single conversion per successful order.
Test cancellation, downgrade and return from external payment.
Reconcile trial starts with mature paid cohorts and refunds.

## Choose a counter-move

Compare direct rivals, manual work and doing nothing.
Capture dated public offers in a common region and currency.
Apply the competitor worksheet at a fixed seat count and usage.
Separate first-year discounts from renewal economics.
Look for an underserved job where existing proof supports a narrower promise.
Test a bundle, migration aid or clearer cost example before discounting.
Write the downside and abandonment threshold for each proposal.

## Run App Store Optimization

Build a locale-specific map of query, job and supporting feature.
Use [App Store search guidance](https://developer.apple.com/app-store/search/) for field relevance.
Put the recognizable name and highest-fit descriptor in the title.
Use the subtitle for complementary intent and a concrete benefit.
Spend the keyword field on relevant unused terms separated by commas.
Check current field limits and localized previews in App Store Connect.
Avoid competitor marks, filler, duplicate terms and unsupported features.

Storyboard screenshot one around the result and screenshot two around the workflow.
Use screenshot three to resolve the largest remaining objection.
Verify captions against the actual build at search thumbnail size.
Localize examples, units and actual UI together.
Keep a dated asset and metadata manifest for rollback.
Before launch, verify deep links, availability, support and purchase restoration.
After launch, split search and browse traffic by territory.
Track impressions, product page views, downloads and downstream activation.
Mark concurrent releases and paid bursts as confounders.

## Decide creative fate

Assign one hook, promise, audience and destination per creative ID.
Define attribution delay, spend ceiling and qualified conversion before launch.
Use the playbook to derive a stop condition from unit economics.
Check tracking and landing continuity before assigning blame to a hook.
Pause unsafe or misleading material immediately within authorized scope.
For immature results, distinguish a budget stop from evidence of failure.
Record killed ads even when tracking failed or the campaign ended early.
Turn each early stop into a preflight check with an owner and review date.

## Gate controlled experiments

Write the hypothesis as a directional metric comparison between named variants.
Freeze eligibility, assignment unit, split, exposure and outcome window.
Specify a baseline, absolute minimum detectable effect and business threshold.
Calculate the per-arm sample floor before exposing traffic.
Estimate duration from new eligible units and include full business cycles.
If infeasible, use interviews or usability tests to refine a larger change.

Verify stable assignment and event parity with a dry run.
Monitor allocation, logging and safety separately from efficacy.
Predefine harm thresholds and what triggers suspension.
Do not peek for a winner or extend until significance.
Wait for both the planned enrollment and complete follow-up.
Investigate sample ratio mismatch before interpreting any lift.
Report arm counts, absolute difference, confidence interval and guardrails.
Use the preregistered decision rule even when a subgroup looks promising.
Record null, harmful and inconclusive results in Experiment Learnings.
Return the revised asset, evidence gaps, next decision date and rollback trigger.

---
Canonical reference: [PT](https://aulasdeia.com/skills/growth-marketing-ops) · [ES](https://aulasdeia.com/es/skills/growth-marketing-ops)

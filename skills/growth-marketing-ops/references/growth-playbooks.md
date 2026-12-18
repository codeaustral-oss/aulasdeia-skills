# Growth decision worksheets

All numerical examples below are illustrative. Replace them with observed inputs.

## A. Skeptical Buyer Claim Audit

Use one row per independently falsifiable promise, including implications in screenshots.

| Surface | Exact claim | Skeptic's question | Proof ID | Scope | Score | Decision |
|---|---|---|---|---|---|---|
| Hero | Save five hours weekly | Compared with what task? | Missing | Unknown | 0 | Remove number |
| Demo | Export a signed PDF | Can I open it elsewhere? | D1 | Desktop build 4 | 2 | Link sample |

Score 0 for absent evidence, 1 for indirect evidence, 2 for direct reproducible evidence within scope.
Require 2 for every material promise. A high average cannot rescue a failed claim.
For a quantitative claim, verify sample selection, baseline, time period and dispersion.
For a testimonial, check wording, permission and whether the design implies a typical result.
For a security claim, verify feature coverage and exclusions against the actual product.
Retest proof links signed out on mobile. Assign a reviewer and expiry date.

Compression check: 640 words to 308 removes 51.9%. If 11 of 12 objections remain covered, restore the missing answer before passing.

## B. Competitor Teardown → Pricing Counter-Move

Fix one scenario. Example: five editors, ten viewers, 500 exports per month, annual billing.
Capture the plan URL, observation date, locale, tax basis and paid seat definition.
Calculate total cost as base + required seats + overage + mandatory add-ons + migration.
Record unknown costs as ranges or unresolved. Never enter zero for an undisclosed fee.

| Option | Monthly equivalent | Annual cash due | Constraint | Counter-move |
|---|---:|---:|---|---|
| Per editor at 12 | 60 | 720 | Viewer rights unclear | Document viewer permissions |
| Flat team at 55 | 55 | 660 | 300 exports | Show cost at 500 before comparing |

Score each response 0–2 on buyer relevance, proof and margin headroom.
Advance only scores ≥5 with no zero. Break ties by reversibility.
Write “For [segment], show [verified difference] at [decision point].”
Measure paid activation and contribution per eligible visitor. Revert on predefined margin harm.

## C. ASO Audit Matrix

Record territory, language, version, device, date and source for each row.

| Field | Pass test | Repair |
|---|---|---|
| Title | Name identifiable when truncated | Front-load distinctive words |
| Subtitle | Adds a supported job | Remove repeated title language |
| Keywords | Unique relevant terms fit field | Replace generic duplicates |
| Category | Matches primary use | Compare peer discovery paths |
| Screens 1–3 | Outcome, method, objection readable | Crop to one action per frame |
| Preview | Silent opening demonstrates value | Start with real output |
| Destination | Installed workflow fulfills promise | Fix deep link or caption |

Score pass 1, fail 0, unknown pending. Require all purchase claims and destinations to pass.
Archive before/after metadata. Compare matched weekday cohorts and flag shifts in traffic mix.

## D. Ad Creative Hook/Kill-Rule Ledger

| ID | Hook | Audience | Live days | Mature spend | Paid | Reason | Enforced preflight | Release |
|---|---|---|---:|---:|---:|---|---|---|
| A7 | Free export | New editors | 4 | 90 | 0 | Export requires payment | Reject free-export hooks on paid route | Verified free path |
| B2 | Live demo | Trial users | 2 | 15 | Unknown | Missing events | Require test receipt before rerun | Receipt reconciled |

Set allowable acquisition cost from realized contribution within the payback horizon minus a safety reserve.
At a target cost of 30, spend of 90 implies three expected acquisitions at target efficiency.
Under a stable independent Poisson model, probability of zero is exp(−3) ≈ 5%.
Use this as a single planned diagnostic after attribution matures. Repeated checks change error rates.
Sparse auctions, learning phases and correlated purchases weaken this approximation.
Always enforce the approved budget cap independently. Record immature stops as unresolved.
For every stop before day 14 add rule ID, scope, forbidden condition, automated or manual check, owner, date and release evidence.
Reject a new brief if any matching rule fails. Preserve superseded rules with their replacement ID.

## E. Sample Size & CRO Experiment Template

Copy and freeze before assignment.

```text
Experiment / owner / version / timestamp
Eligible population / randomization unit / persistent allocation
Treatment B increases seven-day paid conversion versus control A
Numerator / denominator / duplicate policy / missing data treatment
Baseline source / absolute MDE / minimum worthwhile effect
Primary test / alpha / power / allocation / multiplicity plan
Per-arm floor / enrollment end rule / calendar cap / final read date
Safety threshold / allocation check / suspension procedure
Ship rule / rollback owner / learning ID
```

For independent binary outcomes, equal allocation, two-sided alpha .05 and power .80, use the normal approximation.
Let p0 be baseline, p1 = p0 + MDE, m = (p0 + p1)/2. Require both rates strictly between zero and one.

```python
from math import ceil, sqrt
p0, p1 = .04, .05
m = (p0 + p1) / 2
n = ceil(((1.96 * sqrt(2*m*(1-m)) +
           .842 * sqrt(p0*(1-p0) + p1*(1-p1))) / (p1-p0))**2)
print(n)  # per arm
```

Four to five percent is +1 percentage point or +25% relative.
Plan roughly 6,750 units per arm. At 1,000 new units daily, allow at least two weeks plus seven days of follow-up.
Stop enrollment at the first full week boundary after both floors, capped at four weeks.
If the cap arrives early, mark underpowered. Include everyone randomized through the cutoff by assigned arm.
For 50/50 allocation, investigate (nA−nB)²/(nA+nB) > 10.83 as a one-degree-of-freedom mismatch flag.
For large samples use difference B−A ± 1.96 × sqrt(sum of observed p(1−p)/n across arms).
Use score intervals for sparse data and redesign for clustered assignment, sequential looks or multiple primary tests.
Example ship rule: lower bound above zero, point estimate ≥0.5 percentage points, refund guardrail within tolerance and instrumentation valid.
To require the lower bound above an economic threshold, power against that threshold explicitly.
Archive the frozen plan, actual counts, interval, deviations and decision together.

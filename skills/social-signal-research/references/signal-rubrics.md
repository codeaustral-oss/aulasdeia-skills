# Signal rubrics

## Evidence record

Keep one item per permalink and separate rows for counter snapshots.

```text
item_id | platform | canonical_url | original_urls | query_ids | creator_id
published_at | observed_at | timezone | date_precision | evidence_locator
entity_match | grounding_excerpt | format | paid_status | family_id
metric | value | precision | source_method | age_hours | snapshot_id
comment_id | parent_id | excerpt | codes | author_group | buyer_status
```

Use pseudonymous author groups for counting. Preserve public links for verification.
A displayed 1.2K is rounded. Keep the display string and mark any conversion approximate.
A counter of 0 is observed only when the platform displays zero.
If the date is visible only in a capture, link a permitted dated artifact alongside the permalink.

## Outlier scoring

Choose views first when comparable. Otherwise preselect one engagement metric such as comments or a fixed sum of likes and comments available for every peer.
For rate analysis, divide each item's fixed interaction sum by its own positive view count before taking the median.
Freeze the metric and age band before checking which item wins.

1. Select unique earlier same-creator peers passing the matching gates.
2. Drop missing observations and count exclusions. Retain genuine zeros.
3. Sort values. For even n use the mean of the middle two.
4. Compute R = candidate value / peer median when n ≥ 5 and median > 0.
5. Flag R ≥ 3 before rounding. Rank within each comparable group by R, then n, then reach.
6. Label n of 5–9 exploratory. With larger sets still report age mismatch and paid uncertainty.
7. Recompute after dropping the smallest and largest peer individually. Mark threshold crossings fragile.

Example using observed 48-hour views: 80, 90, 100, 120, 900 give median 100.
A candidate with 315 views scores 3.15×. Removing 80 changes the median to 110 and ratio to 2.86×.
Flag the result as fragile. A candidate at 299 views remains below threshold even if displayed as 3.0×.
Do not impute a denominator of one when a creator has a zero median.

## Eight opening archetypes

| Archetype | Observable opening | Reusable construction | Payoff check |
|---|---|---|---|
| Result first | Finished artifact fills frame | Show [result] before [input] | Reproduce the steps |
| Timed challenge | Clock starts on action | Complete [job] in [time] | Show elapsed time |
| Contrarian test | Familiar advice challenged | Test [common rule] under [condition] | Include counterexample |
| Cost reveal | Receipt or itemized bill | Find [hidden cost] in [workflow] | Reconcile totals |
| Side-by-side | Same input in two panes | Compare [methods] on [task] | Hold settings fixed |
| Failure replay | Visible mistake loops | Diagnose [symptom] after [trigger] | Verify the fix |
| Audience filter | Specific role and constraint | For [role] facing [deadline] | Deliver relevant shortcut |
| Open question | Unexpected mismatch | Why does [A] produce [B]? | Answer with evidence |

Score each opening device 0 absent, 1 visible or audible, U unavailable.
Record a frame or phrase for each 1. Do not treat U as a zero.
A high device count describes density. Test effectiveness with retention or qualified responses.

## Comment coding

| Code | Diagnostic question | Illustrative phrase | Action |
|---|---|---|---|
| Pain | What breaks today? | “I retype every row” | Observe import |
| Desire | What outcome matters? | “I want one weekly file” | Prototype schedule |
| Objection | What stops adoption? | “Can guests see payroll?” | Show permissions |
| Jargon | Which term recurs? | “Month-end close” | Test native terminology |
| Switching trigger | What prompted a move? | “We left after the seat cap” | Compare migration paths |

Multiple codes can apply. Count each author once per code per sample.
If three of twelve distinct authors raise price, report 3/12 with three linked examples.
A single author's five replies contribute one. Totals across codes can exceed twelve.
Preserve negative cases and unresolved interpretations. Review ambiguous coding against the full thread.

## Advertising checks

Calculate inclusive observed span as latest activity date minus first activity date plus one calendar day.
A start and an active snapshot establish observed span. Require explicit continuity evidence to call it continuous.
Bucket spans as under 30, 30–59, 60+ or unknown. Separate paused and reissued variants.
Score one point per exact match across audience, promised outcome, price/conditions and CTA destination.
Report matched / checked and unknown fields. A contradictory price blocks reuse regardless of total.
For each family record one anonymized pattern, one alternative explanation for longevity and one testable change.

## Finished brief

Use this order and finish with the action table. Replace bracketed fields with actual dated links.

1. **Decision and scope** — [question], [start through end with zone], [locale], [collection time].
2. **Coverage** — platform, query, route, sort, retrieved, duplicates, excluded, eligible, missing fields and dated search log.
3. **Evidence index** — ID, [source title and date](URL), locator, exact observation, snapshot time, precision.
4. **Outliers** — linked candidate, linked peer IDs, metric, age, n, median, ratio, fragility and limitations.
5. **Openings** — source plus time, observed devices, payoff, reusable slots and hypothesis.
6. **Buyer language** — code, linked excerpt, distinct authors / sample, contrary evidence and decision.
7. **Ad families** — dated activity link, span, continuity, format, angle, congruence and unresolved economics.
8. **Next seven days** — link the evidence behind each proposal and identify the outcome that changes the decision.

| Day | Owner | Deliverable | Decision measure |
|---|---|---|---|
| 1 | Research | Recheck fragile ratios and missing dates | Eligible evidence count |
| 2 | Content | Draft two matched openings | Same payoff and audience |
| 3 | Product | Prototype answer to recurring objection | Task completion |
| 4 | Creative | Build one brand-free angle with original proof | Promise match |
| 5 | Growth | Prepare controlled test and exposure plan | Qualified action rate |
| 6 | Analyst | Validate tracking and sample composition | Reconciled events |
| 7 | Lead | Review mature signals and assign follow-up | Continue, revise or collect more |

When evidence is sparse, replace unsupported tests with concrete collection work. Keep paid activation subject to campaign authorization.

---
name: seo-keyword-radar
description: "Build a zero-subscription SEO and AI-search pipeline from Keyword Planner exports, live SERPs and Search Console. Use to cluster commercial queries, brief useful pages, track citations and prioritize weekly upgrades and directory launches."
---

# SEO keyword radar

Turn a buyer question into a useful page and a measurable acquisition experiment.
Use the [directory and GSC playbook](./references/directory-and-gsc-playbook.md) for API requests, editorial checks and distribution.
Run the [keyword CLI](./scripts/cluster_keywords.py) from this skill directory.

## Define the market

Choose one product, buyer, language, country and search device per analysis.
Identify the job, purchase event and first useful product action.
Record the canonical domain, existing pages and relevant conversion paths.
Separate branded demand from nonbrand discovery.
Preserve observation dates, metric sources and geographic settings.
Keep research, publication and external submission permissions distinct.

Start low-authority sites with a zero-backlink planning assumption.
Look for queries answerable with a product demonstration or original evidence.
Avoid plans that require link purchases or recurring research subscriptions.
Choose a first success measure such as qualified demo starts from nonbrand visits.
Do not treat traffic alone as evidence of buying intent.

## Discover overlooked demand

Build a seed matrix from product nouns and real buyer constraints.
Include the language of support tickets, sales questions and on-site searches.
Remove identifiers and private details before querying public services.

| Dimension | Example | Likely destination |
|---|---|---|
| Job | reconcile invoices | Workflow guide |
| Buyer | invoice software for tutors | Landing page |
| Alternative | spreadsheet vs invoice app | Comparison |
| Constraint | invoice app with offline mode | Feature demo |
| Calculation | invoice late fee calculator | Interactive tool |
| Selection | best invoice apps for small teams | Evaluated shortlist |

Combine only dimensions that describe a plausible request.
For each seed, inspect autocomplete prefixes, question stems and related searches.
Capture exact phrases and their source surface.
Check visible follow-up questions and repeated title language.
Treat suggestions as discovery cues with unknown volume.
Record manually observed gaps such as obsolete screenshots or a missing calculator.

### Use Keyword Planner without a recurring tool fee

Use existing authorized Google Ads access when available.
In Keyword Planner choose Discover new keywords and enter seeds or a relevant page.
Set language, geography, date range and search network deliberately.
Export keyword ideas with average monthly searches to CSV.
Preserve the unmodified export and a record of selected filters.
Avoid launching campaigns or buying ads for research.
When account access is unavailable, proceed with public SERPs and supplied files.

For API access, follow the [request recipe](./references/directory-and-gsc-playbook.md#keyword-planner-request).
Use OAuth, a developer token and a permitted customer account.
Request generateKeywordIdeas and exhaust page tokens within quota.
Record seed provenance before merging related exports.
Keep advertiser competition and bid estimates in separate columns.
Keyword Planner does not supply organic keyword difficulty (KD).
Import KD only from a supplied, documented source.
Use manual feasibility checks when it is absent.

## Prioritize commercial opportunities

Start with reported volume 0–50 and supplied KD 0–5 inclusive.
Review the KD 0, volume 0–10 segment first for underserved purchase intent.
Low or rounded reporting can conceal real demand.
Require corroboration from a buyer question, suggestion or observed impression.
Keep missing metrics separate from measured zero.
When only volume ranges exist, retain the interval in a research sheet.
Use a blank numeric field for unresolved ranges and review those rows separately.
Do not invent midpoints or convert advertiser competition to KD.

Score each candidate on four axes, each from zero to two.

| Axis | 0 | 1 | 2 |
|---|---|---|---|
| Buyer fit | Unrelated | Adjacent | Exact target |
| Purchase proximity | Trivia | Workflow | Evaluation or transaction |
| SERP opening | Strong complete answers | Partial mismatch | Repeated unmet need |
| Proof | No evidence | Reproducible example | Original measured result |

Require buyer fit 2 and proof ≥1 for a production brief.
Prioritize totals ≥6 and break ties by cost to deliver a better answer.
Use CPC as supporting commercial context when measured consistently.
Check demand against product economics before investing in expensive assets.

## Cluster by intent

Use Python 3.9+ with the standard library.
Accept UTF-8 with optional BOM or BOM-marked UTF-16.
Use comma, semicolon or tab delimiters and English headers.
Map localized exports to keyword,volume,kd,cpc before running.
Use decimal points and quote thousands-separated values in CSV.
A keyword column is required. Other columns may be absent.

```sh
./scripts/cluster_keywords.py ideas.csv --max-kd 5 --min-vol 0 --max-vol 50 \
  --commercial --exclude "jobs,salary" --format markdown
./scripts/cluster_keywords.py planner.csv --max-vol 50 --keep-unknown --format json
printf 'keyword,volume,kd,cpc\ninvoice app,10,0,2\nbest invoice apps,5,2,1\n' | \
  ./scripts/cluster_keywords.py -
```

Bounds are inclusive. Active bounds exclude missing values unless --keep-unknown is set.
That switch applies to every bounded field. Review all retained unknowns.
Use repeated --exclude arguments for case-insensitive substring exclusions.
Inspect exclusions for unintended matches inside brand names.
The optional --commercial filter uses English buying and evaluation cues.
Run without it for local languages, specialized jargon and informational support pages.
For non-English markets assign format manually after grouping.

The CLI normalizes Unicode, case and spaces before exact deduplication.
Among eligible duplicates it favors volume, CPC and then lower KD.
It simplifies English plurals and removes common intent modifiers for similarity.
It separates comparison, how-to, tool, listicle and landing candidates.
Within a type it compares token sets to fixed primary keywords.
Jaccard similarity equals intersection size divided by union size.
Use --threshold 0.6 initially and raise it to separate overly broad groups.
Lower it only after inspecting false splits.
The Markdown table shows primary metrics. JSON retains variant metrics.
Avoid summing near-duplicate volumes because Planner can group close variants.

Treat each suggested pillar as a topic anchor.
Support pages contain the pillar tokens and address a distinct question.
Check broad one-word anchors for accidental matches.
Review synonyms, negations, version numbers and brand pairs manually.
Keep one page per verified intent cluster.
Never publish a separate page for every keyword variant.

## Verify live search intent

Search each proposed primary and a representative variant in the target locale.
Record date, device, query, top ten organic URLs and visible special features.
Keep ads and generated answers outside the organic denominator.
Classify each organic result by the task completed on the page.
Count landing pages, guides, comparisons, interactive tools and listicles.
If at least six of ten agree, use that format as the working brief.
For mixed results, inspect the top three and separate competing jobs.
If fewer than ten are available, report coverage and lower confidence.

Compare canonical URL overlap for neighboring clusters.
Five shared results in two complete top tens suggest consolidation.
Two or fewer plus different jobs support separate destinations.
Resolve intermediate cases by inspecting the actual user task.
If live results are unavailable, mark format provisional and list required checks.
Map each cluster to an existing canonical URL before proposing a new one.
Prefer updating an existing matching page to creating competing URLs.

## Produce the page brief

Record the target job, primary, variants, format and missing answer.
Place the primary naturally in title, H1, slug and lead.
Keep the title under 60 characters and preserve established URLs when updating.
Use a readable hyphenated slug for new pages.
Answer the core query within the first 100 words.
Give the decision or result before background material.

For a comparison use common inputs, criteria, tradeoffs and a reproducible verdict.
For a tool expose working inputs, defaults, formula and boundary cases.
For a guide test the sequence from a clean starting state.
For a landing page demonstrate the exact promised workflow.
For a listicle explain inclusion criteria and show who should skip each option.

Embed a 30-second explainer or an equivalent annotated diagram.
Use seconds 0–5 for the question and visible outcome.
Use seconds 5–22 for the decisive action with a real example.
Use seconds 22–30 for verification and the next step.
Add captions, transcript or descriptive alternative text.
Include original data tables or screenshots with method, date and scope.
Remove personal data and verify legibility on mobile.
Reserve media dimensions and defer heavy embeds until interaction.

Add 3–5 purposeful internal links per article.
Connect to the pillar, a prerequisite, a relevant example and a next action as useful.
Link back from the pillar with descriptive anchor text.
Run the [editorial quality linter](./references/directory-and-gsc-playbook.md#editorial-quality-linter).
Resolve blocking defects before requesting publication.

## Iterate from Search Console

Log publication and first confirmed indexing separately.
Use URL Inspection to verify the selected canonical and indexing state.
Wait seven days after confirmed indexing before the first performance review.
If data lags, wait for seven complete reported days.
Filter Search Console by exact page, search type, market and device.
Export query, clicks, impressions, CTR and average position.
Prioritize positions 10–30 with meaningful impressions and a missing answer.
Check competing URLs before editing the target.
Use the [upgrade SOP](./references/directory-and-gsc-playbook.md#gsc-position-1030-upgrade).
Add only the missing H2, FAQ or paragraph supported by evidence.
After a meaningful published change request re-indexing once when authorized.
Record the next crawl and compare matched complete weeks.
Repeat weekly and retain a change log.

## Monitor AI citations and distribution

Choose fixed prompts covering discovery, comparison and a factual product question.
Record engine, model, search mode, locale, date and repeat count.
Save exact cited URLs, brand mentions, factual errors and absent answers separately.
Verify that each cited page supports the generated statement.
Report owned-domain citations per eligible run and sample size.
Keep mention-only runs separate from linked citations.
Repeat with the same settings weekly and report volatility.

Where eligible, [claim the business in ChatGPT Business Hub](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt).
Verify ownership before updating product details or connecting a feed.
Verify the domain in Bing Webmaster Tools and check sitemap processing.
Validate relevant JSON-LD against visible product facts.
Treat llms.txt as an optional public index of canonical resources.
Exclude private routes and check that linked resources remain accessible.
Measure citations directly after changes. Configuration alone cannot establish visibility.

Shortlist relevant entries from the [50-directory checklist](./references/directory-and-gsc-playbook.md#directory-checklist).
Verify current authority, audience, eligibility, free route and listing quality.
Submit only approved listings and track referral conversions by source.
Return the cluster map, live evidence, page brief, linter findings and next review date.

---
Canonical reference: [PT](https://aulasdeia.com/skills/seo-keyword-radar) · [ES](https://aulasdeia.com/es/skills/seo-keyword-radar)

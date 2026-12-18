# Directory and Search Console playbook

## Keyword Planner request

Use the [Google Ads request guide](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-keyword-ideas) to select a supported version and verify account access.
Obtain a developer token via the manager account API Center and authorize the Google Ads OAuth scope with an account user.
Use a runtime credential provider. Avoid printing headers, request traces or raw credentials.
Send an authenticated POST to the following route, substituting version and digits-only customer ID.

```text
https://googleads.googleapis.com/v{version}/customers/{customerId}:generateKeywordIdeas
```

Provide Authorization with the OAuth bearer, developer-token, application/json content type and login-customer-id when acting through a manager.
Example body for English, United States and Google Search.

```json
{
  "language": "languageConstants/1000",
  "geoTargetConstants": ["geoTargetConstants/2840"],
  "keywordPlanNetwork": "GOOGLE_SEARCH",
  "includeAdultKeywords": false,
  "keywordSeed": {"keywords": ["invoice software", "invoice calculator"]},
  "pageSize": 1000
}
```

Select one seed type per call. For a combined seed replace keywordSeed with keywordAndUrlSeed containing keywords and url.
Resolve the actual language and location resource IDs before changing markets.
For each results entry export text as keyword and keywordIdeaMetrics.avgMonthlySearches as volume.
Keep missing metrics blank. Store close variants separately when available.
Preserve lowTopOfPageBidMicros and highTopOfPageBidMicros as bids in account currency divided by 1,000,000.
Never populate CPC with a bid or KD with competitionIndex.
Copy nextPageToken into pageToken with all other inputs unchanged until exhausted.
Stop on repeated tokens, authorization failure or exhausted quota. Back off on transient errors with a bounded retry count.
If access is restricted, export ideas in the UI or use public suggestions. No campaign creation is required by this workflow.

## Editorial quality linter

Run against the rendered page and source data. Record path, severity, evidence, proposed fix and retest result.
Fail release for any blocker. Resolve warnings or record an explicit editorial reason.

| Severity | Test | Failure action |
|---|---|---|
| Block | Page completes the dominant search task | Change format or merge |
| Block | First 100 words answer the question | Lead with outcome and constraints |
| Block | Each material fact has a dated, inspectable basis | Supply evidence or remove |
| Block | Original data, useful tool or tested workflow adds value | Rework thin summaries |
| Block | Variants resolve to one useful canonical destination | Consolidate doorway pages |
| Block | No hidden text, keyword stuffing or scaled near-duplicates | Rewrite around the actual task |
| Block | Paid placements identified and links qualified | Correct relationship markup |
| Block | Structured data matches visible facts | Remove invented ratings and offers |
| Block | Page works on mobile and is crawlable as intended | Repair rendering, directives and canonical |
| Warn | Title length 1–59 and natural primary in title, H1, lead and slug | Edit copy without breaking existing URLs |
| Warn | 3–5 internal links reach relevant live pages | Replace generic or broken anchors |
| Warn | Explainer accessible and original table or screenshot labeled | Add alternative text, method and date |

Check [search spam policies](https://developers.google.com/search/docs/essentials/spam-policies) when evaluating bulk pages or listing campaigns.
Validate dates against actual substantive revisions. Avoid artificial freshness edits.

## GSC position 10–30 upgrade

1. Save canonical URL, first confirmed index date, last crawl and publication version.
2. After seven complete indexed days, export Search results with exact URL, Web, country and device filters. Record reporting dates.
3. Keep query rows with impressions >0 and average position between 10 and 30 inclusive. Separate brand terms.
4. Sort by impressions, then buyer proximity. Inspect the live SERP for the first five candidates.
5. For each query remove the URL filter and check the Pages tab for competing URLs. Compare actual tasks before consolidating.
6. Label each gap as missing answer, weak evidence, format mismatch, wrong URL or already covered.
7. Add a concise paragraph for missing detail, one H2 for a distinct subtask or a visible FAQ for a recurring question. Skip already answered cases.
8. If format is wrong, open a separate rebrief. Avoid cosmetic edits to unrelated sections.
9. Verify the rendered answer, internal links and selected canonical. Save the diff and request indexing once after publication.
10. After recrawl compare seven complete days to the prior matched weekdays. Keep filters constant. Record clicks, impressions, CTR, position and downstream actions.

Example: “invoice app offline sync” at position 17 with 84 impressions and one click merits inspection.
If a relevant landing page lacks conflict handling, add one tested offline-to-online example.
If a guide already answers the question, link to it and check which URL searchers prefer.
Avoid causal claims from week-over-week movement. Note seasonality, changed query mix and anonymized rows.
Calculate aggregate CTR as total clicks / total impressions. Do not average row percentages.
For little evidence extend observation to 28 days. For zero impressions check indexing, canonical and demand before rewriting.

## Directory checklist

Use these 50 candidates to build a high-DR shortlist. Domain ratings change and require a dated measurement.
Record provider, domain or subdomain, DR, date and campaign cutoff before calling an entry high-DR.
If unavailable, mark unverified and prioritize relevant referral audiences separately.
Check each destination for an active submission path, moderation, fees and category eligibility.
Some require a working integration, public repository or real community participation.
Skip paid-only routes, mandatory reciprocal links, inactive sites and unrelated products.
Check a box only after verifying a live listing or recording a skip reason.
Avoid duplicate submissions to syndicated catalogs. Never buy ranking links or manufacture reviews.

### SaaS and business marketplaces

- [ ] 01 [AlternativeTo](https://alternativeto.net/) — identify comparable products.
- [ ] 02 [SaaSHub](https://www.saashub.com/) — verify category and pricing.
- [ ] 03 [StackShare](https://stackshare.io/) — document actual stack usage.
- [ ] 04 [Zapier](https://zapier.com/apps) — publish a working integration.
- [ ] 05 [Slack Marketplace](https://slack.com/marketplace) — verify permission scopes.
- [ ] 06 [Atlassian Marketplace](https://marketplace.atlassian.com/) — provide supported versions.
- [ ] 07 [Google Workspace Marketplace](https://workspace.google.com/marketplace) — review OAuth requirements.
- [ ] 08 [Shopify App Store](https://apps.shopify.com/) — check merchant eligibility.
- [ ] 09 [HubSpot Marketplace](https://ecosystem.hubspot.com/marketplace/apps) — describe synchronized objects.
- [ ] 10 [Salesforce AppExchange](https://appexchange.salesforce.com/) — check partner requirements.

### Developer and open-source ecosystems

- [ ] 11 [GitHub Marketplace](https://github.com/marketplace) — app or action.
- [ ] 12 [npm](https://www.npmjs.com/) — maintained JavaScript package.
- [ ] 13 [PyPI](https://pypi.org/) — installable Python distribution.
- [ ] 14 [Docker Hub](https://hub.docker.com/) — tested image and tags.
- [ ] 15 [SourceForge](https://sourceforge.net/) — project releases and license.
- [ ] 16 [WordPress Plugins](https://wordpress.org/plugins/) — compatible plugin.
- [ ] 17 [Visual Studio Marketplace](https://marketplace.visualstudio.com/) — editor extension.
- [ ] 18 [JetBrains Marketplace](https://plugins.jetbrains.com/) — compatible IDE builds.
- [ ] 19 [crates.io](https://crates.io/) — reusable Rust crate.
- [ ] 20 [RubyGems](https://rubygems.org/) — documented Ruby package.

### AI tools and model catalogs

- [ ] 21 [Hugging Face Spaces](https://huggingface.co/spaces) — functional demo.
- [ ] 22 [Futurepedia](https://www.futurepedia.io/) — select use case.
- [ ] 23 [FutureTools](https://www.futuretools.io/) — show a concrete task.
- [ ] 24 [There’s An AI For That](https://theresanaiforthat.com/) — map to task taxonomy.
- [ ] 25 [Toolify](https://www.toolify.ai/) — verify product locale.
- [ ] 26 [TopAI.tools](https://topai.tools/) — check duplicates.
- [ ] 27 [AI Tool Hunt](https://www.aitoolhunt.com/) — verify pricing labels.
- [ ] 28 [OpenTools](https://opentools.ai/) — document access requirements.
- [ ] 29 [AI Scout](https://aiscout.net/) — identify target user.
- [ ] 30 [Easy With AI](https://easywithai.com/) — provide a sample output.

### Launch platforms and communities

- [ ] 31 [Product Hunt](https://www.producthunt.com/) — prepare demo and maker reply.
- [ ] 32 [Show HN](https://news.ycombinator.com/show) — offer a hands-on artifact.
- [ ] 33 [Indie Hackers](https://www.indiehackers.com/) — share measured build lessons.
- [ ] 34 [BetaList](https://betalist.com/) — verify launch stage.
- [ ] 35 [Launching Next](https://www.launchingnext.com/) — check queue terms.
- [ ] 36 [Uneed](https://www.uneed.best/) — confirm launch availability.
- [ ] 37 [Peerlist](https://peerlist.io/) — connect a builder profile.
- [ ] 38 [Fazier](https://fazier.com/) — verify launch rules.
- [ ] 39 [Microlaunch](https://microlaunch.net/) — check cohort timing.
- [ ] 40 [DevHunt](https://devhunt.org/) — demonstrate developer utility.

### Reviews and vendor discovery

- [ ] 41 [G2](https://www.g2.com/) — claim existing product first.
- [ ] 42 [Capterra](https://www.capterra.com/) — verify vendor record.
- [ ] 43 [GetApp](https://www.getapp.com/) — check shared catalog.
- [ ] 44 [Software Advice](https://www.softwareadvice.com/) — reconcile plan details.
- [ ] 45 [TrustRadius](https://www.trustradius.com/) — confirm category.
- [ ] 46 [Gartner Peer Insights](https://www.gartner.com/reviews/) — verify market coverage.
- [ ] 47 [Trustpilot](https://www.trustpilot.com/) — verify domain ownership.
- [ ] 48 [Crozdesk](https://crozdesk.com/) — supply buyer segment.
- [ ] 49 [GoodFirms](https://www.goodfirms.co/) — distinguish vendor and software.
- [ ] 50 [Clutch](https://clutch.co/) — use only for eligible service offerings.

Track listing, status, owner, submission date, live URL, referral sessions, activated users and 30-day contribution.
Start with three qualified destinations. Expand only when the audience or referral evidence supports the effort.

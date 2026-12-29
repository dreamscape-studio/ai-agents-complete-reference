# Gemini Spark — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | **Pricing and limits** | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Google. Gemini Spark was renamed Task / Tasks in Gemini according to Google's help page; this folder keeps the launch name for findability. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.


Prices are a dated snapshot from official Google posts. Confirm current pricing in your account before paying; do not treat this page as a price list.

## Dated official facts

- 19 May 2026 (I/O): Spark included with Google AI Ultra at the new $100/month tier and the reduced $200/month top tier (from $250), US only at launch, rolling to trusted testers then Ultra beta. The $100 tier carried 5x the Gemini app usage limit of Pro; the $200 tier 20x.
- August 2026: Spark available to Google AI Pro and Ultra subscribers in over 160 countries.
- 17 November 2026: Tasks rolling out free of charge in the US, Japan, Korea, Canada, Australia, and India, with advanced features starting in the US.
- Secondary reporting in December 2026 described free access expanding to about 190 countries and territories, excluding the EEA, Switzerland, the UK, and Nigeria. That expansion is NOT VERIFIED from an official page fetched for this reference; Google's help page says tasks are available everywhere Gemini Apps are supported except those excluded regions, without stating price per region.

## What is NOT VERIFIED

- Current AI Plus, Pro, and Ultra prices in any specific country after the May 2026 announcement.
- Exact compute allowances per plan, and whether free and paid tiers differ in schedule precision or concurrency.
- Business/Workspace preview pricing and eligibility.

## Documented limits

- Up to 15 tasks running at a given time; a schedule will not run while 15 are already running.
- Compute-based usage limits factor in prompt complexity, features used, and chat length; limits refresh every five hours until a weekly cap (May 2026 subscription post) and increase with higher subscriptions.
- Eligibility: 18+, personal Google Account, History on; excluded regions as above.
- Experimental status: mistakes and unintended actions are possible; supervision is part of the product design.

## Buying advice grounded in the above

If Task is free for your account, learn on the free tier with supervised, read-only jobs first. Pay for a higher tier only when compute limits, not curiosity, are the binding constraint, and re-check the official plan page at checkout because 2026 pricing changed repeatedly.

## Pricing snapshot (data file)

Dated snapshot lines recorded in `data/agents.json`, checked 2026-12-29; confirm on the official pricing page before paying.

- Tasks in Gemini (successor to Gemini Spark) is free of charge; Google stated on 2026-12-14 that everyday tasks were already free in 190+ countries (checked 2026-12-29)
- Available everywhere Gemini Apps are supported except the EEA, Nigeria, Switzerland, and the UK; 18+, personal Google Account, History on; work/school accounts not supported
- Optional US Google AI subscriptions raise Tasks access: AI Plus $4.99/month, AI Pro $19.99/month, AI Ultra 5x $99.99/month, AI Ultra 20x $199.99/month
- No standalone price for Tasks in Gemini is published

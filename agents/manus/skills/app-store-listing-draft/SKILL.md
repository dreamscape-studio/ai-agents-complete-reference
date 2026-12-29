---
name: manus-app-store-listing-draft
description: "App store listing draft with Manus: drafting app store listings from build features and screenshots."
---

# App store listing draft — Manus skill

> Unofficial community reference, checked 2026-12-25. Not affiliated with Manus or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../../capabilities.md), [pricing and limits](../../pricing-and-limits.md) and [sources](../../sources.md).

## When to use

Use this when drafting app store listings from build features and screenshots. It is grounded in Manus's documented surfaces: Wide Research, long multi-step cloud-sandbox tasks, web/mobile/game builds, slides and media, data analysis, cloud browser and Browser Operator, automations, Mail Manus, connectors, Manus Studio and the API. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for drafting app store listings from build features and screenshots in one sentence, with deadline and timezone
- Source records or links Manus should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the listing draft with claims checked will be filed outside Manus

## Steps

1. Prepare the inputs below and state the goal for drafting app store listings from build features and screenshots in one sentence with its deadline and ceiling.
2. Let Manus do the reversible research and drafting steps, reporting gaps instead of guessing over them.
3. Check the draft or shortlist against the source before any committing step is attempted.
4. Pass the approval gate below explicitly; silence or a vague summary is never approval.
5. Verify the listing draft with claims checked in the source system, log cost and outcome, and feed corrections back into standing rules.

## Approval gate

Stop and get an explicit yes before claiming unbuilt features. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the listing draft with claims checked exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Manus's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- There is no fixed published per-task credit price, the upper credit-tier ladder is NOT VERIFIED, and continuity after the 2026 ownership disruption must not be assumed.
- Whether Manus supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is claiming unbuilt features; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.
## Worked example

Concrete case: a first working version needed for real users to try, with three must-have flows, a hard list of non-goals, and a review point before anything is published or connected to live data.

You hand Manus the brief in one message, supplying exactly the inputs this skill names:

- The goal for drafting app store listings from build features and screenshots in one sentence, with deadline and timezone.
- Source records or links Manus should work from, and what it must not use.
- Budget, volume or time ceiling, and how it counts toward your monthly limit.
- The must-not list: people, merchants, data or terms that are out of bounds.
- Where the listing draft with claims checked will be filed outside Manus.

You state the outcome in one sentence — "Use this when drafting app store listings from build features and screenshots." — plus the bounds: $90 ceiling where spend applies, decision before the end of the month, nothing committed after Thursday without a fresh yes.

Manus works the reversible steps first — in this skill that includes: check the draft or shortlist against the source before any committing step is attempted. It reports options and evidence before any committing step, not after.

Approval moment: Stop and get an explicit yes before claiming unbuilt features. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: the listing draft with claims checked exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Manus's summary alone. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Over-broad permissions wired in early.** A connector, API key or desktop permission grants far more than the task needs. Recovery: revoke and re-issue with least privilege, audit what was touched, and keep the narrow scope as the standing rule.
- **Unreviewed code or content published.** The artefact ships with the agent's summary as the only review. Recovery: pull it back behind the gate, review the artefact itself (diff, build, pages), and publish only after the checklist passes.
- **It demos well and breaks on real data.** Happy-path testing hides empty states, permissions and error handling. Recovery: run the acceptance test with realistic and hostile inputs, fix the failing flows, and re-test before any launch step.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the listing draft with claims checked exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Manus's summary alone.
- [ ] Approval gate respected: stop and get an explicit yes before claiming unbuilt features. Confirm the approval you gave matches what was actually executed.
- [ ] Permissions granted match the least-privilege list agreed in the brief.
- [ ] Known defects and untested areas are listed explicitly beside the deliverable.
- [ ] The built artefact itself was opened/run and the must-have flows exercised, not just described.
- [ ] Cost accounted: credits spent on the run, logged beside the deliverable with your review minutes, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Generated code and assets are checked for licence and provenance before commercial use; unknown-origin material stays out.
- Nothing is deployed, published or connected to production accounts without explicit approval naming the target.
- Secrets and API keys live in the documented vault/secret store, never in prompts, code or chat.
- Manus runs autonomously in a cloud sandbox and spends credits with no fixed per-task price; the credit ceiling and the review of artefacts (not summaries) are the hard boundaries of this skill.

## Documented capability grounding

This skill rests on documented Manus capabilities in [capabilities](../../capabilities.md): "Build web apps, mobile apps and games; Figma-to-code; app publishing/test builds". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Manus: vendor capability claims for autonomous browsing/code actions are unproven for high-stakes work (NOT VERIFIED).

Skill-specific limit already recorded above: There is no fixed published per-task credit price, the upper credit-tier ladder is NOT VERIFIED, and continuity after the 2026 ownership disruption must not be assumed.

## Related

- [All Manus skills](../README.md)
- [Manus overview](../../README.md)
- [Safety and privacy](../../safety-and-privacy.md)

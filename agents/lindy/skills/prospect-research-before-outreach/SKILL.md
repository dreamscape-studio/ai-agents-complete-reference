---
name: prospect-research-before-outreach
description: "Prospect Research Before Outreach skill."
---

# Lindy — Prospect research before outreach

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Outreach fails because it is generic. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Prospect list
- approved sources
- personalisation fields

## Workflow

1. Gather public facts about the prospect's company and role
2. Record source and date per fact
3. Draft outreach using at most two verified facts
4. Mark unverifiable claims NOT VERIFIED and exclude them

## Guardrail

No scraped personal data beyond what your policy and law allow — when in doubt, exclude.

## Evidence of done

Research note per prospect with sources. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Confident wrong personalisation is worse than honest generic outreach.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Concrete case: a pipeline review where a dozen records are stale, three leads went quiet after a first reply, and one enterprise prospect must not receive the standard sequence.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Prospect list.
- Approved sources.
- Personalisation fields.

You state the outcome in one sentence — "Outreach fails because it is generic." — plus the bounds: £40 ceiling where spend applies, decision before the end of the month, nothing committed after Monday without a fresh yes.

Lindy works the reversible steps first — in this skill that includes: draft outreach using at most two verified facts. It reports options and evidence before any committing step, not after.

Approval moment: No scraped personal data beyond what your policy and law allow — when in doubt, exclude. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Research note per prospect with sources. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Confident wrong personalisation is worse than honest generic outreach. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Competitor claim repeated without a source.** A pricing or feature claim enters a deck from a stale page. Recovery: date-stamp every competitor fact, link its source, and drop anything that cannot be re-verified today.
- **CRM updated with inferred facts.** The agent writes guesses (budget, timeline, decision-maker) into fields as if the prospect said them. Recovery: mark inferred values as inferred with their source, and revert any field that cannot be traced to a real message or call.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: research note per prospect with sources.
- [ ] Approval gate respected: no scraped personal data beyond what your policy and law allow — when in doubt, exclude. Confirm the approval you gave matches what was actually executed.
- [ ] Every sent message went to a consented, non-suppressed recipient.
- [ ] Competitor facts in the output carry a source link and check date.
- [ ] Changed CRM records show source and timestamp for each new value.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Discounts, terms and commitments in outreach need the same approval as sending them in a contract.
- Outbound messages follow consent and opt-out law for the recipient's region; volume never outruns the suppression list's freshness.
- Prospect personal data is minimised to business contact details with a lawful basis, and never enriched from dubious sources.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.

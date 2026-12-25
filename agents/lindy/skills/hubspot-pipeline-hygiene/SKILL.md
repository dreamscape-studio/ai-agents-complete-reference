---
name: hubspot-pipeline-hygiene
description: "Hubspot Pipeline Hygiene skill."
---

# Lindy — HubSpot pipeline hygiene

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

CRM stages rot because updates depend on memory. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Pipeline stages
- required fields
- stale threshold

## Workflow

1. Flag deals with no activity past the threshold
2. Propose stage changes with evidence from email/meetings
3. Require human approval for stage moves past qualification
4. Report hygiene weekly to the pipeline owner

## Guardrail

Hygiene nudges must not become fabricated activity.

## Evidence of done

Hygiene report with proposed vs approved changes. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Auto-advancing stages inflates forecasts; evidence first.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Worked through one real-shaped case: a pipeline review where a dozen records are stale, three leads went quiet after a first reply, and one enterprise prospect must not receive the standard sequence.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Pipeline stages.
- Required fields.
- Stale threshold.

You state the outcome in one sentence — "CRM stages rot because updates depend on memory." — plus the bounds: £250 ceiling where spend applies, decision within 48 hours, nothing committed after Friday without a fresh yes.

Lindy works the reversible steps first — in this skill that includes: require human approval for stage moves past qualification. It reports options and evidence before any committing step, not after.

Approval moment: Hygiene nudges must not become fabricated activity. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Hygiene report with proposed vs approved changes. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Auto-advancing stages inflates forecasts; evidence first. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Outreach sent to someone who opted out or already bought.** Stale suppression lists produce spam or an embarrassing duplicate pitch. Recovery: stop the sequence, apologise once plainly, fix the suppression source, and re-check the whole list before resuming.
- **Competitor claim repeated without a source.** A pricing or feature claim enters a deck from a stale page. Recovery: date-stamp every competitor fact, link its source, and drop anything that cannot be re-verified today.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: hygiene report with proposed vs approved changes.
- [ ] Approval gate respected: hygiene nudges must not become fabricated activity. Confirm the approval you gave matches what was actually executed.
- [ ] Changed CRM records show source and timestamp for each new value.
- [ ] Every sent message went to a consented, non-suppressed recipient.
- [ ] Competitor facts in the output carry a source link and check date.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Prospect personal data is minimised to business contact details with a lawful basis, and never enriched from dubious sources.
- Discounts, terms and commitments in outreach need the same approval as sending them in a contract.
- Outbound messages follow consent and opt-out law for the recipient's region; volume never outruns the suppression list's freshness.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.

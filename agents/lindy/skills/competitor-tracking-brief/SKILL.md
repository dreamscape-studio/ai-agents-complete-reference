---
name: competitor-tracking-brief
description: "Competitor Tracking Brief skill."
---

# Lindy — Competitor tracking brief

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Competitor moves are noticed late and anecdotally. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Competitor list
- sources to watch
- what counts as material

## Workflow

1. Check named public sources on a routine
2. Report only material changes: pricing, product, positioning
3. Quote the source and date
4. Separate fact from your interpretation

## Guardrail

Public sources only; never use saved logins to enter a competitor's non-public areas.

## Evidence of done

Dated brief with source links per claim. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Vendor marketing pages change silently; archive the wording you relied on.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Worked through one real-shaped case: a pipeline review where a dozen records are stale, three leads went quiet after a first reply, and one enterprise prospect must not receive the standard sequence.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Competitor list.
- Sources to watch.
- What counts as material.

The instruction names the outcome ("Competitor moves are noticed late and anecdotally."), the ceiling ($60 where money applies), the decision point (inside ten days) and the deadline (Saturday).

Lindy works the reversible steps first — in this skill that includes: quote the source and date. It reports options and evidence before any committing step, not after.

Approval moment: Public sources only; never use saved logins to enter a competitor's non-public areas. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Dated brief with source links per claim. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Vendor marketing pages change silently; archive the wording you relied on. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Competitor claim repeated without a source.** A pricing or feature claim enters a deck from a stale page. Recovery: date-stamp every competitor fact, link its source, and drop anything that cannot be re-verified today.
- **CRM updated with inferred facts.** The agent writes guesses (budget, timeline, decision-maker) into fields as if the prospect said them. Recovery: mark inferred values as inferred with their source, and revert any field that cannot be traced to a real message or call.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: dated brief with source links per claim.
- [ ] Approval gate respected: public sources only; never use saved logins to enter a competitor's non-public areas. Confirm the approval you gave matches what was actually executed.
- [ ] Changed CRM records show source and timestamp for each new value.
- [ ] Every sent message went to a consented, non-suppressed recipient.
- [ ] Competitor facts in the output carry a source link and check date.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Discounts, terms and commitments in outreach need the same approval as sending them in a contract.
- Outbound messages follow consent and opt-out law for the recipient's region; volume never outruns the suppression list's freshness.
- Prospect personal data is minimised to business contact details with a lawful basis, and never enriched from dubious sources.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "CRM updates, lead response/prospecting, client reports, invoice chasing, review requests, ad-spend monitoring, competitor tracking, social-post drafting". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: official pricing pages conflicted on entry price/credits on the check date, so exact credit cost is NOT VERIFIED until checked in workspace Billing.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.

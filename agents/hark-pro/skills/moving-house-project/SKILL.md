---
name: hark-pro-moving-house-project
description: "Coordinate a house move as a Project: viewings, contracts, utilities, address changes."
---

# Moving House Project (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Coordinate a house move as a Project: viewings, contracts, utilities, address changes.

## Hark surface
Projects plus Handoff forms. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Sequence tasks by dependency: notice, contract, utilities, movers, address updates
2. Track deposits and refund conditions per provider
3. Handoff prepares forms; signatures and payments stay approved step by step

## Approval gate
Signing, paying deposits, or cancelling existing utilities. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Task board with owners, deadlines, confirmation references. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Cancelling the old utility before the new supply is confirmed. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a household job with a fixed deadline, two quotes that are not directly comparable, and a decision that must weigh total cost, availability and who is actually trusted to do the work.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

You state the outcome in one sentence — "Coordinate a house move as a Project: viewings, contracts, utilities, address changes." — plus the bounds: £180 ceiling where spend applies, decision before the end of the month, nothing committed after Monday without a fresh yes.

Hark Pro works the reversible steps first — in this skill that includes: track deposits and refund conditions per provider. It reports options and evidence before any committing step, not after.

Approval moment: Signing, paying deposits, or cancelling existing utilities. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Task board with owners, deadlines, confirmation references. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Cancelling the old utility before the new supply is confirmed. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Unvetted provider given access.** A booking hands keys, codes or unsupervised home access to someone never checked. Recovery: verify identity, reviews and insurance yourself, limit access to the job window, and change codes afterwards.
- **Deadline slips with no fallback.** The single chosen provider cancels and the fixed date (move, event, test) is exposed. Recovery: keep the runner-up warm until the job is confirmed in writing, with cancellation terms recorded.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: task board with owners, deadlines, confirmation references.
- [ ] Approval gate respected: signing, paying deposits, or cancelling existing utilities. Confirm the approval you gave matches what was actually executed.
- [ ] Provider identity/credentials were checked in a source independent of the agent's summary.
- [ ] Payment made matches the agreed stage (deposit vs completion) and amount.
- [ ] Written confirmation shows scope, total price, date/time and cancellation terms.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Home access (keys, codes, alarm details) is granted narrowly, time-boxed, and never stored in chat or shared notes.
- Deposits and payments follow written quotes; large upfront payments to unverified providers are refused.
- Children, pets and vulnerable household members' details are shared only where the booking genuinely needs them.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Projects plus Handoff forms. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: independent verification of computer-use performance claims is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)

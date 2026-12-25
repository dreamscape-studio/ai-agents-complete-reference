---
name: hark-pro-refund-and-return-chasing
description: Delegate the tedious follow-up on refunds and returns, with merchant contact kept polite and evidenced.
---

# Refund And Return Chasing (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Delegate the tedious follow-up on refunds and returns, with merchant contact kept polite and evidenced.

## Hark surface
Handoff plus email. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Record order number, amount, promised refund date and merchant policy
2. Chase on a fixed cadence, escalating tone only with approval
3. Keep every merchant reply linked to the claim

## Approval gate
Accepting store credit instead of a refund, or closing a claim. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Claim log with dates, replies and money actually received. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Declaring victory on a promised refund that never arrives. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a household job with a fixed deadline, two quotes that are not directly comparable, and a decision that must weigh total cost, availability and who is actually trusted to do the work.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

The instruction names the outcome ("Delegate the tedious follow-up on refunds and returns, with merchant contact kept polite and evidenced."), the ceiling (£250 where money applies), the decision point (before the end of the month) and the deadline (Saturday).

Hark Pro works the reversible steps first — in this skill that includes: chase on a fixed cadence, escalating tone only with approval. It reports options and evidence before any committing step, not after.

Approval moment: Accepting store credit instead of a refund, or closing a claim. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Claim log with dates, replies and money actually received. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Declaring victory on a promised refund that never arrives. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Deadline slips with no fallback.** The single chosen provider cancels and the fixed date (move, event, test) is exposed. Recovery: keep the runner-up warm until the job is confirmed in writing, with cancellation terms recorded.
- **Quote excludes the expensive part.** The headline price omits parts, call-out fees, disposal or VAT, and the real total surfaces on the day. Recovery: require itemised written quotes on the same scope before choosing, and agree what happens if extra work is found.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: claim log with dates, replies and money actually received.
- [ ] Approval gate respected: accepting store credit instead of a refund, or closing a claim. Confirm the approval you gave matches what was actually executed.
- [ ] Written confirmation shows scope, total price, date/time and cancellation terms.
- [ ] Provider identity/credentials were checked in a source independent of the agent's summary.
- [ ] Payment made matches the agreed stage (deposit vs completion) and amount.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Children, pets and vulnerable household members' details are shared only where the booking genuinely needs them.
- Home access (keys, codes, alarm details) is granted narrowly, time-boxed, and never stored in chat or shared notes.
- Deposits and payments follow written quotes; large upfront payments to unverified providers are refused.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Handoff plus email. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: usage limits are described only as multiples, not concrete quotas, so exact headroom for a long run is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)

---
name: hark-pro-lost-booking-recovery
description: "Recover a booking you cannot find: search email, merchant accounts and confirmations systematically."
---

# Lost Booking Recovery (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Recover a booking you cannot find: search email, merchant accounts and confirmations systematically.

## Hark surface
Email integration plus Handoff. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Search connected email for merchant names and date ranges
2. Check merchant account order history via Handoff with approval
3. Record the recovered reference in the Project

## Approval gate
Resetting passwords on merchant accounts. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Recovered confirmation or a clear not-found report with places searched. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Password resets triggered casually, locking accounts. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a household job with a fixed deadline, two quotes that are not directly comparable, and a decision that must weigh total cost, availability and who is actually trusted to do the work.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

The instruction names the outcome ("Recover a booking you cannot find: search email, merchant accounts and confirmations systematically."), the ceiling (£250 where money applies), the decision point (within 48 hours) and the deadline (Monday).

Hark Pro works the reversible steps first — in this skill that includes: check merchant account order history via Handoff with approval. It reports options and evidence before any committing step, not after.

Approval moment: Resetting passwords on merchant accounts. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Recovered confirmation or a clear not-found report with places searched. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Password resets triggered casually, locking accounts. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Deadline slips with no fallback.** The single chosen provider cancels and the fixed date (move, event, test) is exposed. Recovery: keep the runner-up warm until the job is confirmed in writing, with cancellation terms recorded.
- **Quote excludes the expensive part.** The headline price omits parts, call-out fees, disposal or VAT, and the real total surfaces on the day. Recovery: require itemised written quotes on the same scope before choosing, and agree what happens if extra work is found.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: recovered confirmation or a clear not-found report with places searched.
- [ ] Approval gate respected: resetting passwords on merchant accounts. Confirm the approval you gave matches what was actually executed.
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

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Email integration plus Handoff. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: the country availability list is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)

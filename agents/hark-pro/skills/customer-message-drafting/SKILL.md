---
name: hark-pro-customer-message-drafting
description: Draft customer replies with Hark while tone, refunds and promises stay human-approved.
---

# Customer Message Drafting (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Draft customer replies with Hark while tone, refunds and promises stay human-approved.

## Hark surface
Email/Slack integrations. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Provide tone examples and refund policy limits
2. Drafts cite the order or ticket they answer
3. Any promise of money, dates or exceptions needs approval

## Approval gate
Sending, refunding, or offering compensation. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Draft queue with policy checks marked. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
A friendly draft promising what the business cannot deliver. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a household job with a fixed deadline, two quotes that are not directly comparable, and a decision that must weigh total cost, availability and who is actually trusted to do the work.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

You state the outcome in one sentence — "Draft customer replies with Hark while tone, refunds and promises stay human-approved." — plus the bounds: £75 ceiling where spend applies, decision before the end of the month, nothing committed after Tuesday without a fresh yes.

Hark Pro works the reversible steps first — in this skill that includes: drafts cite the order or ticket they answer. It reports options and evidence before any committing step, not after.

Approval moment: Sending, refunding, or offering compensation. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Draft queue with policy checks marked. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** A friendly draft promising what the business cannot deliver. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Quote excludes the expensive part.** The headline price omits parts, call-out fees, disposal or VAT, and the real total surfaces on the day. Recovery: require itemised written quotes on the same scope before choosing, and agree what happens if extra work is found.
- **Unvetted provider given access.** A booking hands keys, codes or unsupervised home access to someone never checked. Recovery: verify identity, reviews and insurance yourself, limit access to the job window, and change codes afterwards.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: draft queue with policy checks marked.
- [ ] Approval gate respected: sending, refunding, or offering compensation. Confirm the approval you gave matches what was actually executed.
- [ ] Written confirmation shows scope, total price, date/time and cancellation terms.
- [ ] Provider identity/credentials were checked in a source independent of the agent's summary.
- [ ] Payment made matches the agreed stage (deposit vs completion) and amount.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Deposits and payments follow written quotes; large upfront payments to unverified providers are refused.
- Children, pets and vulnerable household members' details are shared only where the booking genuinely needs them.
- Home access (keys, codes, alarm details) is granted narrowly, time-boxed, and never stored in chat or shared notes.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Email/Slack integrations. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: usage limits are described only as multiples, not concrete quotas, so exact headroom for a long run is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)

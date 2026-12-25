---
name: hark-pro-travel-disruption-response
description: When travel breaks, use Handoff research to find rebooking options while you decide.
---

# Travel Disruption Response (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
When travel breaks, use Handoff research to find rebooking options while you decide.

## Hark surface
Handoff research. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. State the hard deadline and acceptable airports/stations
2. Options show arrival time, cost and who pays — airline or you
3. Keep original booking references in the Project

## Approval gate
Accepting a refund instead of rebooking, or paying for alternatives. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Options table with times, costs and claim references. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Cancelling the original leg before the replacement is confirmed. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Concrete case: a two-leg trip with one tight connection, a latest acceptable arrival the same evening, and a traveller who would rather pay a modest fare difference than risk an overnight misconnect.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

You state the outcome in one sentence — "When travel breaks, use Handoff research to find rebooking options while you decide." — plus the bounds: $60 ceiling where spend applies, decision within the hour, nothing committed after Thursday without a fresh yes.

Hark Pro works the reversible steps first — in this skill that includes: options show arrival time, cost and who pays — airline or you. It reports options and evidence before any committing step, not after.

Approval moment: Accepting a refund instead of rebooking, or paying for alternatives. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Options table with times, costs and claim references. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Cancelling the original leg before the replacement is confirmed. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Stale fare or seat quoted as live.** Availability moved between the search and your approval, so the option you approved no longer exists at that price. Recovery: require a time-stamped re-quote with total price and fare rules before any payment, and treat every earlier number as expired.
- **Duplicate or orphaned booking.** A replacement is bought while the original (or the carrier's free rebooking) is still valid, leaving two tickets and one refund fight. Recovery: confirm in the carrier's system which single reference is live, cancel the duplicate inside its free window if one exists, and keep both references in your own records.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: options table with times, costs and claim references.
- [ ] Approval gate respected: accepting a refund instead of rebooking, or paying for alternatives. Confirm the approval you gave matches what was actually executed.
- [ ] A live booking reference exists in the carrier/hotel system and matches the approved dates, names and total.
- [ ] Every leg shows local times with dates, and connection margins are explicit.
- [ ] Cancellation/refund terms for what was bought are recorded next to the reference.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Passport, visa and payment-document numbers are never pasted into chat; document readiness is checked by expiry dates and names, not by sharing the documents.
- If the carrier or hotel owes a free change (delay, cancellation, overbooking), that route is exhausted before any new money is spent.
- No ticket, room or transfer is paid for until the total price, fare/room rules and cancellation terms are shown and approved; a screenshot of a search result is not a booking.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

This skill rests on documented Hark Pro capabilities in [capabilities](../../capabilities.md): "Projects for larger undertakings such as travel or job searches". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: the country availability list is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)

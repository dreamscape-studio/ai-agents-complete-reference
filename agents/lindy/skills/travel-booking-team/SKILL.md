---
name: lindy-travel-booking-team
description: "Team travel booking with Lindy: coordinating team travel bookings with policy checks."
---

# Team travel booking — Lindy skill

> Unofficial community reference, checked 2026-12-25. Not affiliated with Lindy or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../../capabilities.md), [pricing and limits](../../pricing-and-limits.md) and [sources](../../sources.md).

## When to use

Use this when coordinating team travel bookings with policy checks. It is grounded in Lindy's documented surfaces: Slack/Teams teammate work, connected inbox, calendar, CRM and documents, meeting notes, phone calls, routines, approval guardrails, per-active-user seats and the shared expiring credit pool. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for coordinating team travel bookings with policy checks in one sentence, with deadline and timezone
- Source records or links Lindy should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the travel record with receipts will be filed outside Lindy

## Steps

1. Prepare the inputs below and state the goal for coordinating team travel bookings with policy checks in one sentence with its deadline and ceiling.
2. Let Lindy do the reversible research and drafting steps, reporting gaps instead of guessing over them.
3. Check the draft or shortlist against the source before any committing step is attempted.
4. Pass the approval gate below explicitly; silence or a vague summary is never approval.
5. Verify the travel record with receipts in the source system, log cost and outcome, and feed corrections back into standing rules.

## Approval gate

Stop and get an explicit yes before booking outside policy. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the travel record with receipts exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Lindy's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Official pricing pages conflicted on the check date, so entry price and credits must be verified in workspace Billing or checkout; HIPAA use requires Enterprise with a signed BAA.
- Whether Lindy supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is booking outside policy; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.
## Worked example

Take a concrete case — a two-leg trip with one tight connection, a latest acceptable arrival the same evening, and a traveller who would rather pay a modest fare difference than risk an overnight misconnect.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- The goal for coordinating team travel bookings with policy checks in one sentence, with deadline and timezone.
- Source records or links Lindy should work from, and what it must not use.
- Budget, volume or time ceiling, and how it counts toward your monthly limit.
- The must-not list: people, merchants, data or terms that are out of bounds.
- Where the travel record with receipts will be filed outside Lindy.

You state the outcome in one sentence — "Use this when coordinating team travel bookings with policy checks." — plus the bounds: £75 ceiling where spend applies, decision today, nothing committed after Monday without a fresh yes.

Lindy works the reversible steps first — in this skill that includes: check the draft or shortlist against the source before any committing step is attempted. It reports options and evidence before any committing step, not after.

Approval moment: Stop and get an explicit yes before booking outside policy. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: the travel record with receipts exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Lindy's summary alone. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Timezone or date-line slip.** Departure/arrival times are read in the wrong zone and the plan breaks by hours. Recovery: restate every leg in local time at each airport with the date spelled out, and re-check connections against minimum connect times before approving.
- **Stale fare or seat quoted as live.** Availability moved between the search and your approval, so the option you approved no longer exists at that price. Recovery: require a time-stamped re-quote with total price and fare rules before any payment, and treat every earlier number as expired.
- **Duplicate or orphaned booking.** A replacement is bought while the original (or the carrier's free rebooking) is still valid, leaving two tickets and one refund fight. Recovery: confirm in the carrier's system which single reference is live, cancel the duplicate inside its free window if one exists, and keep both references in your own records.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the travel record with receipts exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Lindy's summary alone.
- [ ] Approval gate respected: stop and get an explicit yes before booking outside policy. Confirm the approval you gave matches what was actually executed.
- [ ] Every leg shows local times with dates, and connection margins are explicit.
- [ ] Cancellation/refund terms for what was bought are recorded next to the reference.
- [ ] A live booking reference exists in the carrier/hotel system and matches the approved dates, names and total.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- No ticket, room or transfer is paid for until the total price, fare/room rules and cancellation terms are shown and approved; a screenshot of a search result is not a booking.
- Passport, visa and payment-document numbers are never pasted into chat; document readiness is checked by expiry dates and names, not by sharing the documents.
- If the carrier or hotel owes a free change (delay, cancellation, overbooking), that route is exhausted before any new money is spent.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Phone calls on its own number: answering, messages, booking meetings, making calls". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

Skill-specific limit already recorded above: Official pricing pages conflicted on the check date, so entry price and credits must be verified in workspace Billing or checkout; HIPAA use requires Enterprise with a signed BAA.

## Related

- [All Lindy skills](../README.md)
- [Lindy overview](../../README.md)
- [Safety and privacy](../../safety-and-privacy.md)

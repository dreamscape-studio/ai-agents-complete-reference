---
name: doti-bookings-purchases-optimisation-routine
description: "Bookings and Purchases: Optimisation Routine for Doti, grounded in documented capabilities checked 2026-12-25."
---

# Bookings and Purchases: Optimisation Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for optimisation routine work centred on bookings and purchases. Documented basis: terms describe help with bookings, reservations and purchases. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Spending ceiling per category
- Refundability requirements
- Confirmation evidence you require
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Require options with full totals first
2. Approve the exact item, seller, date and total
3. Save confirmations outside the thread

## Guardrails specific to this skill
- Design against: Duplicate booking from a retry after a slow confirmation.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Paying or booking waits for your yes on the final total screen. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Confirmation number verified with the merchant or venue. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Duplicate booking from a retry after a slow confirmation.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.


## Worked example

**Input.** You message Doti: "Watch this for me: optimisation routine work centred on bookings and purchases. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Saturday 13 February evening or when I say stop. Quiet hours always apply."

**Run.** For optimisation routine work centred on bookings and purchases, Doti works the skill in order: (1) Require options with full totals first; (2) Approve the exact item, seller, date and total; (3) Save confirmations outside the thread. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (optimisation routine work centred on bookings and purchases), plus a plain statement of anything still open. That matches this skill's evidence bar: Confirmation number verified with the merchant or venue. Check it against the source system, not against Doti's own summary of itself.

## Failure modes and recovery

- **Duplicate booking from a retry after a slow confirmation — the named risk for bookings and purchases: optimisation routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in bookings and purchases: optimisation routine, that means 'optimisation routine work centred on bookings and purchases' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Confirm the watcher's expiry/stop rule is recorded and still wanted.
- [ ] Evidence for bookings and purchases: optimisation routine is present and checked at the source: Confirmation number verified with the merchant or venue.
- [ ] Inputs for bookings and purchases: optimisation routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in bookings and purchases: optimisation routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.
- Alert channels respect the same quiet hours as every other proactive message.
- Doti-specific, applied to bookings and purchases: optimisation routine: Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.

## Capability grounding

For bookings and purchases: optimisation routine (optimisation routine work centred on bookings and purchases), this skill rests on documented Doti capability: scheduled routines (for example a 7 AM weekday headline roundup) and persistent memory of preferences, people and projects until deleted or expired (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.

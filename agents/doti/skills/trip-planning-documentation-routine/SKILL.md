---
name: doti-trip-planning-documentation-routine
description: "Trip and Weekend Planning: Documentation Routine for Doti, grounded in documented capabilities checked 2026-12-25."
---

# Trip and Weekend Planning: Documentation Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for documentation routine work centred on trip and weekend planning. Documented basis: trip planning suggests venues and lodging within constraints. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Dates, party, budget and must-haves
- Booking authority per category
- Cancellation flexibility required
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Ask for options with totals, not bookings
2. Check one lodging cancellation policy in the fine print
3. Book only after totals and terms are shown

## Guardrails specific to this skill
- Design against: A non-refundable booking made from an options request.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Booking lodging or transport waits for your explicit confirmation. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Options table with totals and cancellation terms. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A non-refundable booking made from an options request.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.


## Worked example

**Input.** You message Doti: "Handle this: documentation routine work centred on trip and weekend planning. Dates are Wednesday 08 September evening, party of 5; show me the exact option with total cost and cancellation terms before anything is booked in my name."

**Run.** For documentation routine work centred on trip and weekend planning, Doti works the skill in order: (1) Ask for options with totals, not bookings; (2) Check one lodging cancellation policy in the fine print; (3) Book only after totals and terms are shown. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a confirmation reference with route/venue, date-time in local timezone, total paid, and cancellation deadline, tied to this job (documentation routine work centred on trip and weekend planning), plus a plain statement of anything still open. That matches this skill's evidence bar: Options table with totals and cancellation terms. Check it against the source system, not against Doti's own summary of itself.

## Failure modes and recovery

- **A non-refundable booking made from an options request — the named risk for trip and weekend planning: documentation routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **The cheapest option hides a non-refundable fare, a long layover, or a baggage fee that changes the real comparison.** Recovery: Compare on total cost plus terms (refund, bags, layover), and require those three fields in every option shown.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in trip and weekend planning: documentation routine, that means 'documentation routine work centred on trip and weekend planning' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Check the cancellation/change deadline is recorded where you will see it before it passes.
- [ ] Confirm names on the booking match ID exactly, letter for letter.
- [ ] Evidence for trip and weekend planning: documentation routine is present and checked at the source: Options table with totals and cancellation terms.
- [ ] Inputs for trip and weekend planning: documentation routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in trip and weekend planning: documentation routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Location sharing for a trip stays time-boxed: share the itinerary only with named people and stop sharing after return.
- Keep your own copies of confirmations outside the agent, so a shutdown or lockout cannot strand a trip.
- Passport, ID, and payment details never go into chat; enter them only on the provider's own checkout.
- Doti-specific, applied to trip and weekend planning: documentation routine: Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For trip and weekend planning: documentation routine (documentation routine work centred on trip and weekend planning), this skill rests on documented Doti capability: trip and weekend planning with venue and lodging suggestions (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.

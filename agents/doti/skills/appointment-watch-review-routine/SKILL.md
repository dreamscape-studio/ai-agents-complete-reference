---
name: doti-appointment-watch-review-routine
description: "Appointment Watching: Review Routine for Doti, grounded in documented capabilities checked 2026-12-25."
---

# Appointment Watching: Review Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for review routine work centred on appointment watching. Documented basis: website watching can check for earlier appointment slots each morning. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Site, service and acceptable date window
- Check cadence and alert threshold
- Booking authority if a slot opens
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Define the window and alert-only rule first
2. Verify one alert against the live site yourself
3. Decide booking authority before a slot appears

## Guardrails specific to this skill
- Design against: A slot booked at a time you cannot attend.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Booking the slot waits for your confirmation unless you pre-authorised exact bounds. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Alert text matched against the live booking page. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A slot booked at a time you cannot attend.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.


## Worked example

**Input.** You message Doti: "Watch this for me: review routine work centred on appointment watching. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Saturday 15 May at 14:45 or when I say stop. Quiet hours always apply."

**Run.** For review routine work centred on appointment watching, Doti works the skill in order: (1) Define the window and alert-only rule first; (2) Verify one alert against the live site yourself; (3) Decide booking authority before a slot appears. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (review routine work centred on appointment watching), plus a plain statement of anything still open. That matches this skill's evidence bar: Alert text matched against the live booking page. Check it against the source system, not against Doti's own summary of itself.

## Failure modes and recovery

- **A slot booked at a time you cannot attend — the named risk for appointment watching: review routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **A delay, gate, or schedule change alert arrives after the decision point it was meant to inform.** Recovery: Set the alert threshold and cadence around your decision points, and verify critical changes directly with the airline or venue.
- **Background silence is read as success: the phone stays quiet, so you assume the job finished when it may still be waiting on a site, a login, or your reply — in appointment watching: review routine, that means 'review routine work centred on appointment watching' looks finished when it is not.** Recovery: Ask for a status text by a named time even if unfinished ('report by 18:00 either way'), and treat no report as unknown, never as done; check the actual artifact before relying on it.

## Verification checklist

- [ ] Confirm the watcher's expiry/stop rule is recorded and still wanted.
- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Evidence for appointment watching: review routine is present and checked at the source: Alert text matched against the live booking page.
- [ ] Inputs for appointment watching: review routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in appointment watching: review routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.
- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Doti-specific, applied to appointment watching: review routine: Doti runs in the cloud in a private workspace, never on your phone or computer, and not every action requires a separate confirmation, so approval gates on send/book/buy/submit must be stated explicitly.
- Location sharing for a trip stays time-boxed: share the itinerary only with named people and stop sharing after return.

## Capability grounding

For appointment watching: review routine (review routine work centred on appointment watching), this skill rests on documented Doti capability: opening real websites, checking pages and filling forms; terms also describe help with bookings, reservations, purchases and transmitting documents by fax at your direction, plus website watching (for example checking an appointment site every morning) (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: models used, API/MCP/developer access, group-chat support, file types and size limits, maximum routine frequency, country availability, and whether Doti can place phone calls.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.

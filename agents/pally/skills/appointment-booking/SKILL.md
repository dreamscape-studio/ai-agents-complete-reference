---
name: pally-appointment-booking
description: Book or move appointments by web or outbound call. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Appointment Booking and Rescheduling

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Book or move appointments by web or outbound call. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Give the service, provider if fixed, and your acceptable windows.
2. State what may be shared with the provider and what may not.
3. Approve the slot before it is confirmed in your name.
4. Require a confirmation and a calendar entry that agree.

## Message to send

```text
Please handle this: Book or move appointments by web or outbound call. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Pally is messaging-native: it lives in iMessage, RCS with SMS fallback, WhatsApp or Telegram, plus phone calls and email, with no ordinary Pally mobile app to install. Write instructions as short, complete messages, because the thread is the interface and the audit trail.

## Evidence of done

A confirmed slot with a matching calendar entry. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Sharing more personal detail than the booking needs; minimum data, every time.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Priya asks Pally to handle book or move appointments by web or outbound call, supplying the week of 2027-01-07, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event. The agent works read-only/draft-only first and returns a day-by-day plan with conflicts flagged, prep blocks placed, travel/buffer time included, and proposed moves listed for your approval rather than applied silently. Mid-run, the step "State what may be shared with the provider and what may not" is where Priya checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with confirmed slot with a matching calendar entry, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A recurring event's exception (holiday, one-off move) is treated as the rule, creating a phantom conflict.** Recovery: check the single occurrence against the series, label exceptions explicitly, and re-issue the plan. Re-run only the affected part of book or move appointments by web or outbound call, not the whole task, and compare against the first result.
- **Time-zone conversion shifts a meeting by an hour after a DST change or a trip.** Recovery: show both zones for every cross-zone event and confirm the organiser's zone before moving anything. Note it in the run log beside confirmed slot with a matching calendar entry, with the date it was caught.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Then re-check the promised evidence (confirmed slot with a matching calendar entry) before closing the run.
- **Two events overlap only because travel time was ignored, so the day is impossible as drawn.** Recovery: add realistic buffers, mark the day infeasible, and propose which event moves instead of silently double-booking. Record the correction against this skill's inputs (the week of 2027-01-07, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event) so the next run starts clean.
- **Known limit bites: Sharing more personal detail than the booking needs; minimum data, every time.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — confirmed slot with a matching calendar entry — checked against the source records, not the agent's summary.
- [ ] Every conflict shown is real (same time, same person) and every proposed move names who is affected.
- [ ] All times carry a time zone, and prep/travel buffers appear as their own blocks.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Inviting, declining or moving events that affect other people waits for your approval; your own private blocks may be drafted freely (in this skill: the week of 2027-01-07, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event).
- Private event titles/details are not copied into shared calendars or briefs beyond free/busy unless you say so — applied here to book or move appointments by web or outbound call.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in book or move appointments by web or outbound call; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: morning briefs, tasks and reminders, and calendar-aware meeting preparation over messaging (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

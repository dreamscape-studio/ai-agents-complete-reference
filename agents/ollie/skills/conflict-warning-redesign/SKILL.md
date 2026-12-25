---
name: ollie-conflict-warning-redesign
description: "Historical/migration skill: recreate schedule-conflict warnings without crying wolf. Ollie shut down 2026-11-06; use for preservation, migration, or replacement evaluation, never as a live Ollie procedure."
---

# Skill: Conflict warning redesign

[Ollie overview](../../README.md) | [Skills index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Recreate schedule-conflict warnings without crying wolf. This skill exists because the text-message assistant that once carried part of this work closed on 2026-11-06; the job now is to preserve the workflow in household-owned form or rebuild it deliberately elsewhere.

## When to use it

- During the first month after the shutdown, while recollection and old threads are still available.
- Again whenever a replacement service is adopted, changed, or itself shows continuity risk.
- Before granting any new agent access to family email, calendars, or children's routines.

## Inputs to gather first

- Shared calendars
- travel times
- pickup duties

## Procedure

1. Define a conflict: overlap, impossible travel, one adult needed in two places.
2. Warn only when a decision is needed, with the two options stated.
3. Track false alarms for a month and tune the definition.

## Output and evidence

A conflict definition with a false-alarm log and tuning date. Keep the output with the household records, dated, so a later reader can tell what was verified and what was remembered. Anything you could not confirm stays labelled NOT VERIFIED.

## Pitfall this skill guards against

Warnings so frequent the family stops reading them.

## Done when

- The output above exists and a second household member has read it.
- Open gaps are written as tasks with owners, not left as assumptions.
- No step depends on Ollie being reachable; if a step names the old text thread, it is reading history, not sending to a live service.

## Worked example

Scenario: a Monday 17:45 meeting with Jonas that collides with a recurring block, in a week where two calendars disagree. The job is recreate schedule-conflict warnings without crying wolf. Run it by hand or with a replacement you have chosen, using the historical Ollie workflow as the specification — Ollie itself shut down on 2026-11-06 and cannot execute any step.

Inputs handed over:
- Shared calendars — named concretely, with dates or versions where they exist
- Travel times — as it stands today, checked before sending
- Pickup duties — complete, including the awkward exceptions
- Plus, stated up front: the time zone every time is stated in, who must attend, and what may be moved without asking.

Request: "Rebuild this without Ollie: Recreate schedule-conflict warnings without crying wolf. Show me the plan first and flag anything you cannot confirm as NOT VERIFIED."

Output that counts: A conflict definition with a false-alarm log and tuning date, produced for the Monday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — warnings so frequent the family stops reading them.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The event is created in the wrong time zone or on the wrong calendar, so invitees see a different time.** Recovery: read back the stored event with its zone and calendar name, fix it, and re-send the invitation rather than assuming invitees saw the correction.
- **Moving one occurrence silently moves the whole recurring series.** Recovery: state 'this occurrence only' or 'the series' explicitly and verify a later occurrence is unchanged afterwards.
- **A conflict is resolved by deleting the event other people rely on.** Recovery: restore it, and resolve by moving your own block or asking the owner; deletions of shared events need the owner's yes.

## Verification checklist

- [ ] The evidence this skill promises actually exists: a conflict definition with a false-alarm log and tuning date.
- [ ] The middle step was really done, not skipped: "warn only when a decision is needed, with the two options stated".
- [ ] The stored event shows the agreed date, time, zone and calendar.
- [ ] The attendee list matches who was actually invited.
- [ ] A neighbouring occurrence of any recurring series is untouched unless intended.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Deleting or moving an event with other attendees requires explicit approval naming those attendees.
- Private event titles and notes are not exposed to a shared or work calendar to make scheduling easier.
- Holds and tentative blocks are labelled as such so nobody treats them as commitments.
- Ollie-specific boundary: Ollie is closed — it shut down effective 2026-11-06 — so this skill is historical/migration reference only and must never be run as a live Ollie procedure or depend on the old text thread answering. Post-shutdown data-deletion timing and export format beyond the promised text export are NOT VERIFIED; treat any surviving family data as sensitive and keep it under household control (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Ollie capability: (historical) reminders and schedule-conflict/deadline warnings (see [capabilities](../../capabilities.md)). The safety rules above follow [Ollie safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ollie sources.

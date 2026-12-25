---
name: martin-meet-link-check
description: Meet Link Check with Martin, the single-user executive-assistant style agent. Use when events with Meet links fail at the worst moment when the link is missing or wrong.
---

# Meet Link Check (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Events with Meet links fail at the worst moment when the link is missing or wrong.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Ask Martin to list upcoming video events without a link or with a link that does not match the platform named
2. Fix links before invitations go out, not five minutes before
3. Put dial-in or fallback instructions in the event notes for external guests
4. Test one link yourself after a batch fix

## Guardrail
Do not paste personal meeting links into public threads.

## Evidence of done
List of linkless events reduced to zero, with one tested link.

## Worked example

Scenario: a Friday 14:00 meeting with Sam that collides with a recurring block, in a week where two calendars disagree. The job is meet link check. Hand Martin the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- The material behind "meet link check", gathered before the request is sent
- Plus, stated up front: the time zone every time is stated in, who must attend, and what may be moved without asking.

Request: "Meet link check. Constraints: the time zone every time is stated in, who must attend, and what may be moved without asking. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: List of linkless events reduced to zero, with one tested link, produced for the Friday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — do not paste personal meeting links into public threads.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The event is created in the wrong time zone or on the wrong calendar, so invitees see a different time.** Recovery: read back the stored event with its zone and calendar name, fix it, and re-send the invitation rather than assuming invitees saw the correction.
- **Moving one occurrence silently moves the whole recurring series.** Recovery: state 'this occurrence only' or 'the series' explicitly and verify a later occurrence is unchanged afterwards.
- **A conflict is resolved by deleting the event other people rely on.** Recovery: restore it, and resolve by moving your own block or asking the owner; deletions of shared events need the owner's yes.

## Verification checklist

- [ ] The evidence this skill promises actually exists: list of linkless events reduced to zero, with one tested link.
- [ ] The middle step was really done, not skipped: "put dial-in or fallback instructions in the event notes for external guests".
- [ ] The stored event shows the agreed date, time, zone and calendar.
- [ ] The attendee list matches who was actually invited.
- [ ] A neighbouring occurrence of any recurring series is untouched unless intended.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Deleting or moving an event with other attendees requires explicit approval naming those attendees.
- Private event titles and notes are not exposed to a shared or work calendar to make scheduling easier.
- Holds and tentative blocks are labelled as such so nobody treats them as commitments.
- Martin-specific boundary: contact texting/calling needs phone-number connection and iOS contact sync (no Android app was found), key background features are Pro-only, and continuity is NOT VERIFIED — secondary reporting says the founders pivoted in Jan 2026 while plans remained on sale, with no official status notice found. Keep your own copies of anything this skill produces so a pivot or shutdown cannot take it with it (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Martin capability: calendar reading, creation, updating and rescheduling, including recurring events and Meet links (see [capabilities](../../capabilities.md)). The safety rules above follow [Martin safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Martin sources.
## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.

---
name: martin-reschedule-negotiation-skill
description: Reschedule negotiation by email discipline with Martin. Use when the deliverable is alternative times offered to attendees with a clear reply deadline and the approval gate must stay human.
---

# Reschedule negotiation by email discipline (Martin)

[Martin overview](../../README.md) | [All Martin skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Martin or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever reschedule negotiation by email lands on you and the deliverable is alternative times offered to attendees with a clear reply deadline.

Grounding: Martin is a single-user executive-assistant style agent reachable by phone call, SMS, WhatsApp, email, Slack, iOS app and web, with Gmail/Outlook inbox work, multi-account calendar work, to-dos, reminders, notes, research, contact texting/calling after phone-number connection and iOS contact sync, image analysis and PDF/TXT/CSV parsing; Pro adds wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts/triage. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: the original invite and attendee replies
- Deliverable: alternative times offered to attendees with a clear reply deadline
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: old slot released only after the new one is confirmed

## Steps

1. State the outcome in one sentence: alternative times offered to attendees with a clear reply deadline, from the original invite and attendee replies, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify old slot released only after the new one is confirmed.
4. Approve the exact action only; treat double-booking while the old slot still stands as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes before Martin sends mail, texts or calls a contact, books or moves a calendar event, or applies labels/folders in bulk. For reschedule negotiation by email specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is double-booking while the old slot still stands. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Old slot released only after the new one is confirmed.
- The deliverable itself (alternative times offered to attendees with a clear reply deadline) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- No free plan, and Basic is limited to 2 tasks at a time with limited proactive actions.
- Contact texting/calling requires phone-number connection and iOS contact sync; no Android app was found.
- Secondary reporting of a January 2026 founder pivot, with the site/app still selling plans, has no official status notice and is NOT VERIFIED
- Pricing context: Basic $21/month billed yearly or $35 monthly (basic models, limited proactive actions, 2 tasks at a time); Pro $30 yearly-billed or $49 monthly (most advanced models, unlimited proactive actions and custom tasks); 7-day trial, no permanent free plan (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a Thursday 14:00 meeting with Ruth that collides with a recurring block, in a week where two calendars disagree. The job is alternative times offered to attendees with a clear reply deadline. Hand Martin the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: the original invite and attendee replies, opened and checked before the request is sent
- Plus, stated up front: the time zone every time is stated in, who must attend, and what may be moved without asking.

Request: "Alternative times offered to attendees with a clear reply deadline. Constraints: the time zone every time is stated in, who must attend, and what may be moved without asking. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Old slot released only after the new one is confirmed, produced for the Thursday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — double-booking while the old slot still stands.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The event is created in the wrong time zone or on the wrong calendar, so invitees see a different time.** Recovery: read back the stored event with its zone and calendar name, fix it, and re-send the invitation rather than assuming invitees saw the correction.
- **Moving one occurrence silently moves the whole recurring series.** Recovery: state 'this occurrence only' or 'the series' explicitly and verify a later occurrence is unchanged afterwards.
- **A conflict is resolved by deleting the event other people rely on.** Recovery: restore it, and resolve by moving your own block or asking the owner; deletions of shared events need the owner's yes.

## Verification checklist

- [ ] The evidence this skill promises actually exists: old slot released only after the new one is confirmed.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify old slot released only after the new one is confirmed".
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

This skill sits on documented Martin capability: email reading, drafting and replying with Gmail labels or Outlook folders; and calendar reading, creation, updating and rescheduling, including recurring events and Meet links (see [capabilities](../../capabilities.md)). The safety rules above follow [Martin safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Martin sources.
## Related

- [Martin overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)

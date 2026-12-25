---
name: martin-reminder-trigger-design-skill
description: Reminder trigger design discipline with Martin. Use when the deliverable is reminders that fire early enough to act, not at the deadline and the approval gate must stay human.
---

# Reminder trigger design discipline (Martin)

[Martin overview](../../README.md) | [All Martin skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Martin or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever reminder trigger design lands on you and the deliverable is reminders that fire early enough to act, not at the deadline.

Grounding: Martin is a single-user executive-assistant style agent reachable by phone call, SMS, WhatsApp, email, Slack, iOS app and web, with Gmail/Outlook inbox work, multi-account calendar work, to-dos, reminders, notes, research, contact texting/calling after phone-number connection and iOS contact sync, image analysis and PDF/TXT/CSV parsing; Pro adds wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts/triage. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: Martin reminders tied to calendar events
- Deliverable: reminders that fire early enough to act, not at the deadline
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: trigger time minus travel and preparation time is still positive

## Steps

1. State the outcome in one sentence: reminders that fire early enough to act, not at the deadline, from Martin reminders tied to calendar events, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify trigger time minus travel and preparation time is still positive.
4. Approve the exact action only; treat a reminder that arrives after travel time has already passed as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes before Martin sends mail, texts or calls a contact, books or moves a calendar event, or applies labels/folders in bulk. For reminder trigger design specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is a reminder that arrives after travel time has already passed. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Trigger time minus travel and preparation time is still positive.
- The deliverable itself (reminders that fire early enough to act, not at the deadline) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- No free plan, and Basic is limited to 2 tasks at a time with limited proactive actions.
- Contact texting/calling requires phone-number connection and iOS contact sync; no Android app was found.
- Business tier price/details and the basic-vs-advanced model identities are NOT VERIFIED
- Pricing context: Basic $21/month billed yearly or $35 monthly (basic models, limited proactive actions, 2 tasks at a time); Pro $30 yearly-billed or $49 monthly (most advanced models, unlimited proactive actions and custom tasks); 7-day trial, no permanent free plan (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a Wednesday that must fit a 08:15 deadline, two follow-ups owed to Jonas, and one task that has slipped three times. The job is reminders that fire early enough to act, not at the deadline. Hand Martin the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: Martin reminders tied to calendar events, opened and checked before the request is sent
- Plus, stated up front: the fixed points that cannot move, the one outcome that makes the day count, and what may be dropped.

Request: "Reminders that fire early enough to act, not at the deadline. Constraints: the fixed points that cannot move, the one outcome that makes the day count, and what may be dropped. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Trigger time minus travel and preparation time is still positive, produced for the Wednesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — a reminder that arrives after travel time has already passed.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The plan is a list of everything, sequenced by nothing, so the deadline item is reached last.** Recovery: require the plan to sequence by deadline and dependency, and to name what is deliberately dropped.
- **Reminders multiply until they are ignored, including the one that mattered.** Recovery: cap reminder count per item and escalate by changing channel or owner, not by repeating louder.
- **A slipped task is rescheduled unchanged for the fourth time.** Recovery: shrink it, delegate it, or kill it explicitly; a fourth identical reschedule is a decision to avoid.

## Verification checklist

- [ ] The evidence this skill promises actually exists: trigger time minus travel and preparation time is still positive.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify trigger time minus travel and preparation time is still positive".
- [ ] Fixed points and deadlines appear in the plan at their real times.
- [ ] Every follow-up names its owner and next date.
- [ ] Dropped items are listed as dropped, not silently missing.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- A plan that contacts other people still passes the approval gate before any message is sent.
- Proactive check-ins stay inside the hours and channels you set; quiet hours are a boundary, not a suggestion.
- Personal notes captured for planning are not quoted back to other people as context.
- Martin-specific boundary: contact texting/calling needs phone-number connection and iOS contact sync (no Android app was found), key background features are Pro-only, and continuity is NOT VERIFIED — secondary reporting says the founders pivoted in Jan 2026 while plans remained on sale, with no official status notice found. Keep your own copies of anything this skill produces so a pivot or shutdown cannot take it with it (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Martin capability: to-dos, reminders and notes (see [capabilities](../../capabilities.md)). The safety rules above follow [Martin safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Martin sources.
## Related

- [Martin overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)

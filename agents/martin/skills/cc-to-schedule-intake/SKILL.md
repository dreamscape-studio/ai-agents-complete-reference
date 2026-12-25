---
name: martin-cc-to-schedule-intake
description: Cc-to-Schedule Intake with Martin, the single-user executive-assistant style agent. Use when pro Cc-to-schedule lets you copy Martin into a thread to arrange a meeting.
---

# Cc-to-Schedule Intake (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Pro Cc-to-schedule lets you copy Martin into a thread to arrange a meeting.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Write the constraints in the same email: duration, windows, timezone, location or Meet link
2. State who must attend and who is optional
3. Ask Martin to confirm the booked slot back to the thread only after checking all calendars
4. Check the created event yourself the first few times

## Guardrail
Copying Martin in exposes the thread content to the service; do not Cc on sensitive matters.

## Evidence of done
Created event with attendees, timezone and link verified by you.

## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.

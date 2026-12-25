---
name: martin-reschedule-without-chaos
description: Reschedule Without Chaos with Martin, the single-user executive-assistant style agent. Use when moving a meeting involves attendees, links and sometimes a thread.
---

# Reschedule Without Chaos (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Moving a meeting involves attendees, links and sometimes a thread.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. State the reason category and the new windows you can offer
2. Ask Martin to draft the reschedule message before changing the event
3. Update the event, the Meet link if needed, and the thread in that order
4. Confirm attendees received the change, not just that the event moved

## Guardrail
Changing the event silently while attendees plan around the old time is the classic failure.

## Evidence of done
Old time, new time, message sent and attendee acknowledgement.

## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.

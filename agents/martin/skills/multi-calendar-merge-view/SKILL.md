---
name: martin-multi-calendar-merge-view
description: Multi-Calendar Merge View with Martin, the single-user executive-assistant style agent. Use when google, Apple iCloud and Outlook calendars are each documented up to five.
---

# Multi-Calendar Merge View (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Google, Apple iCloud and Outlook calendars are each documented up to five.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Name each calendar's role: work, personal, family, bookings
2. Ask for one merged day view with the source calendar on every event
3. Decide which calendar receives new events by default
4. Keep one calendar as the only place tentative holds live

## Guardrail
Merged views hide which account an invite came from; check the source before replying.

## Evidence of done
Merged week view with source tags you verified against each app.

## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.

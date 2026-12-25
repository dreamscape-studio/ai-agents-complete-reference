---
name: martin-scheduling-email-negotiation
description: Scheduling Email Negotiation with Martin, the single-user executive-assistant style agent. Use when martin drafts or sends email to find a time when Cc-to-schedule is not suitable.
---

# Scheduling Email Negotiation (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Martin drafts or sends email to find a time when Cc-to-schedule is not suitable.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Give three concrete windows instead of open-ended availability
2. Set a reply deadline after which Martin reports back rather than chasing endlessly
3. Require Martin to hold, not book, until the other side confirms
4. Confirm the final event details to all parties in one message

## Guardrail
Open-ended availability leaks your whole calendar pattern; offer windows, not your diary.

## Evidence of done
Sent options, the confirmed slot and the calendar event matching each other.

## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.

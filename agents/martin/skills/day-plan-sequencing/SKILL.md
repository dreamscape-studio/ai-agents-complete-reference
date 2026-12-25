---
name: martin-day-plan-sequencing
description: Day Plan Sequencing with Martin, the single-user executive-assistant style agent. Use when a calendar full of events is not a plan for the day.
---

# Day Plan Sequencing (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
A calendar full of events is not a plan for the day.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Ask Martin to order the day: fixed events, then tasks by deadline and energy
2. Insert buffers after calls that usually overrun
3. Name the one outcome that makes the day a success
4. End with what gets dropped if the day slips by two hours

## Guardrail
Sequencing must respect quiet hours and existing commitments, not optimise them away.

## Evidence of done
Ordered day plan with buffers and a named drop candidate.

## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.

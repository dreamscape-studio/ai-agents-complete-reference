---
name: martin-research-task-briefing
description: Research Task Briefing with Martin, the single-user executive-assistant style agent. Use when research tasks are documented, but open-ended research returns open-ended answers.
---

# Research Task Briefing (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Research tasks are documented, but open-ended research returns open-ended answers.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. State the decision the research informs and the deadline
2. Ask for options with sources, prices and dates, not a prose essay
3. Require Martin to mark anything it could not verify
4. Cap the scope: three options, one recommendation, reasons

## Guardrail
Research without sources is opinion with confidence.

## Evidence of done
Options table with source links and NOT VERIFIED marks.

## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.

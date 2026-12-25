---
name: martin-image-question-briefing
description: Image Question Briefing with Martin, the single-user executive-assistant style agent. Use when analysing an image, for example a photographed notice or whiteboard.
---

# Image Question Briefing (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Analysing an image, for example a photographed notice or whiteboard.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Say what to extract: dates, names, amounts, action items
2. Ask Martin to mark anything illegible instead of guessing
3. Confirm extracted dates against your calendar before acting
4. Keep the original image as the record

## Guardrail
Illegible text guessed confidently is worse than admitted uncertainty.

## Evidence of done
Extraction with illegible parts flagged.

## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.

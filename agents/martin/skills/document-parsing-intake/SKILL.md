---
name: martin-document-parsing-intake
description: Document Parsing Intake with Martin, the single-user executive-assistant style agent. Use when images and PDF, TXT and CSV parsing are documented across interfaces.
---

# Document Parsing Intake (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Images and PDF, TXT and CSV parsing are documented across interfaces.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Send the document with the exact question it must answer
2. Ask for extracted values in a table with page or row references
3. Spot-check three values against the original
4. File the extraction with the source document, not instead of it

## Guardrail
Parsed numbers can be silently wrong; money and dates get human eyes.

## Evidence of done
Extraction table with spot-check results.

## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.

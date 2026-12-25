---
name: martin-inbox-search-brief
description: Inbox Search Brief with Martin, the single-user executive-assistant style agent. Use when you need everything about one matter across connected accounts.
---

# Inbox Search Brief (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
You need everything about one matter across connected accounts.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Name the matter, people and date range
2. Ask Martin to search each connected account separately and tag results by account
3. Require message dates and senders, not just conclusions
4. End with what is missing or contradictory across accounts

## Guardrail
Search results are evidence only when you can open the original message.

## Evidence of done
Dated, account-tagged result list with gaps named.

## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.

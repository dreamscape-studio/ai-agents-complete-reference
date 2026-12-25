---
name: martin-approval-gate-design
description: Approval Gate Design with Martin, the single-user executive-assistant style agent. Use when deciding what Martin may do alone, must ask about, and must never do.
---

# Approval Gate Design (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
Deciding what Martin may do alone, must ask about, and must never do.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. List actions in three columns: alone, ask first, never
2. Put sending in your name and spending in ask-first by default
3. Move an action to alone only after repeated correct handling
4. Review the gate after any incident

## Guardrail
Approval gates you approve reflexively are not gates; read what you approve.

## Evidence of done
Gate card Martin repeats back accurately.

## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.

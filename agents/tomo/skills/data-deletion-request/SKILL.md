---
name: tomo-data-deletion-request
description: Data deletion request with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Data deletion request — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Requesting deletion of personal data.

## What you provide
- Account phone/email and what to delete.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including account phone/email and what to delete.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A submitted request with a date logged.

## Guardrail
Privacy policy states deletion within 30 days via form, subject to retention duties.

## Worked example

Illustrative, not a transcript. Situation: a stored preference about your task history is wrong and keeps skewing new tasks. The skill's job here: Requesting deletion of personal data.

- **Input you send Tomo:** "Data deletion request. I am giving you: Account phone/email and what to delete. Constraints: deadline Monday 18 January 2027, and do not delete or export anything beyond the scope I named without asking first. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A submitted request with a date logged. In this example that means a deletion record naming what was deleted, when, and what was kept and why, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** "Deleted" with no record of scope, while copies remain in threads or backups (NOT VERIFIED either way).

## Failure modes and recovery

- **Export that will not open:** the export is a proprietary dump you cannot read. Recovery: export early, open it, and check the fields you would actually need after leaving.
- **Memory drift:** a stale preference silently overrides your current instruction. Recovery: audit stored preferences on a cadence and correct them explicitly, in writing.
- **Wrong-person data:** facts about someone else are stored as if they were yours. Recovery: separate whose data it is before storing, especially from group threads.
- **Ignoring the caution above:** Privacy policy states deletion within 30 days via form, subject to retention duties. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a submitted request with a date logged.
- [ ] Corrected preferences read back exactly as you stated them.
- [ ] The export opens and contains the records you sampled for.
- [ ] The read-back matches your inputs exactly: Account phone/email and what to delete.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Privacy policy states deletion within 30 days via form, subject to retention duties.
- Keep your own copies of confirmations and records; do not let the service be the only copy.
- Sensitive categories (health, finances, identity documents) get the shortest retention you can set.
- Texts and connected data are processed on Mapo Labs' service and by AI model providers acting for it; authorised team members may review conversations (documented).

## Capability grounding

This skill relies on text-first chat with goal memory and proactive check-ins about habits and progress (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

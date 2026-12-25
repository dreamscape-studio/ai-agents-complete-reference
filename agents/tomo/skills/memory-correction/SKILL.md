---
name: tomo-memory-correction
description: Memory correction with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Memory correction — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Fixing something tomo remembers wrongly.

## What you provide
- The wrong fact and the correct version.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including the wrong fact and the correct version.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A corrected memory to confirm back.

## Guardrail
Ask tomo to repeat the corrected version so errors surface.

## Worked example

Illustrative, not a transcript. Situation: your task history now holds 8 items from the last month and you want the sensitive ones gone by Friday 8 January 2027. The skill's job here: Fixing something tomo remembers wrongly.

- **Input you send Tomo:** "Memory correction. I am giving you: The wrong fact and the correct version. Constraints: deadline Friday 8 January 2027, and do not delete or export anything beyond the scope I named without asking first. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A corrected memory to confirm back. In this example that means an export file you have opened and spot-checked, stored outside the service, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** "Deleted" with no record of scope, while copies remain in threads or backups (NOT VERIFIED either way).

## Failure modes and recovery

- **Partial deletion:** the visible record is deleted but thread copies or exports remain. Recovery: define deletion scope (task, account, thread, export) before asking, and record what was confirmed.
- **Export that will not open:** the export is a proprietary dump you cannot read. Recovery: export early, open it, and check the fields you would actually need after leaving.
- **Memory drift:** a stale preference silently overrides your current instruction. Recovery: audit stored preferences on a cadence and correct them explicitly, in writing.
- **Ignoring the caution above:** Ask tomo to repeat the corrected version so errors surface. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a corrected memory to confirm back.
- [ ] The deletion record names scope and date, and a spot-check finds the items gone.
- [ ] Corrected preferences read back exactly as you stated them.
- [ ] The read-back matches your inputs exactly: The wrong fact and the correct version.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Ask tomo to repeat the corrected version so errors surface.
- Sensitive categories (health, finances, identity documents) get the shortest retention you can set.
- Other people's messages and data are not yours to export, share or delete on their behalf.
- STOP/START/HELP controls texting; disconnect Google/Health integrations you stop using.

## Capability grounding

This skill relies on goal memory: learning goals and carrying context across conversations (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

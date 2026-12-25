---
name: tomo-community-sharing-optout
description: Community sharing opt-out with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Community sharing opt-out — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Controlling tomo community insight sharing.

## What you provide
- Whether you opted in.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including whether you opted in.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
An opt-out tomo confirms.

## Guardrail
Privacy policy says telling tomo to leave yours out stops future community sharing.

## Worked example

Illustrative, not a transcript. Situation: you are preparing to leave the service and need stored preferences exported before Friday 8 January 2027. The skill's job here: Controlling tomo community insight sharing.

- **Input you send Tomo:** "Community sharing opt-out. I am giving you: Whether you opted in. Constraints: deadline Friday 8 January 2027, and do not delete or export anything beyond the scope I named without asking first. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** An opt-out tomo confirms. In this example that means a deletion record naming what was deleted, when, and what was kept and why, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** "Deleted" with no record of scope, while copies remain in threads or backups (NOT VERIFIED either way).

## Failure modes and recovery

- **Wrong-person data:** facts about someone else are stored as if they were yours. Recovery: separate whose data it is before storing, especially from group threads.
- **Partial deletion:** the visible record is deleted but thread copies or exports remain. Recovery: define deletion scope (task, account, thread, export) before asking, and record what was confirmed.
- **Export that will not open:** the export is a proprietary dump you cannot read. Recovery: export early, open it, and check the fields you would actually need after leaving.
- **Ignoring the caution above:** Privacy policy says telling tomo to leave yours out stops future community sharing. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: an opt-out tomo confirms.
- [ ] The deletion record names scope and date, and a spot-check finds the items gone.
- [ ] Corrected preferences read back exactly as you stated them.
- [ ] The read-back matches your inputs exactly: Whether you opted in.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Privacy policy says telling tomo to leave yours out stops future community sharing.
- Keep your own copies of confirmations and records; do not let the service be the only copy.
- Sensitive categories (health, finances, identity documents) get the shortest retention you can set.
- Texts and connected data are processed on Mapo Labs' service and by AI model providers acting for it; authorised team members may review conversations (documented).

## Capability grounding

This skill relies on group chats it can join or start at your request, with replies visible to all participants (documented in terms/privacy policy); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

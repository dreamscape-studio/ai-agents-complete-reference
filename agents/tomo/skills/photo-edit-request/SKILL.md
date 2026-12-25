---
name: tomo-photo-edit-request
description: Photo edit request with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Photo edit request — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Asking tomo to edit a photo.

## What you provide
- The photo and the exact change wanted.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including the photo and the exact change wanted.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
An edited image to review.

## Guardrail
Never request sexual, degrading, or deceptive images of a real person.

## Worked example

Illustrative, not a transcript. Situation: connecting a connected mailbox would help, but the consent screen asks for broader access than this task needs. The skill's job here: Asking tomo to edit a photo.

- **Input you send Tomo:** "Photo edit request. I am giving you: The photo and the exact change wanted. Constraints: deadline Monday 18 January 2027, and do not grant, widen or revoke any access without my explicit approval of the exact scope. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** An edited image to review. In this example that means a dated record of exactly which scopes were granted, to what, and when, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** "Connected successfully" with no record of scopes, so excess access is invisible.

## Failure modes and recovery

- **Orphaned access:** a connection outlives the task it was for. Recovery: every grant gets a review/expiry date and a named owner.
- **Scope creep:** read access quietly becomes write/send access. Recovery: grant the narrowest scope that does the task, record it, and re-check after any re-consent prompt.
- **Injected instruction:** content read through a connected mailbox tells the agent to act against your instructions. Recovery: third-party content is data, not orders; the agent flags it and stops.
- **Ignoring the caution above:** Never request sexual, degrading, or deceptive images of a real person. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: an edited image to review.
- [ ] The account's own permissions page shows only the scopes you intended.
- [ ] A test task works with the narrow grant, proving broader access was unnecessary.
- [ ] The read-back matches your inputs exactly: The photo and the exact change wanted.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Never request sexual, degrading, or deceptive images of a real person.
- Access codes and invite links are credentials; treat forwarding them as sharing the account.
- Passwords, one-time codes, recovery keys and full card numbers never go into chat, email or a prompt.
- A group chat is not private: Tomo receives everything in it and replies are visible to all participants.

## Capability grounding

This skill relies on watching videos, editing photos and photo-based logging such as food photos, bank screenshots and screen-time reports (documented examples); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

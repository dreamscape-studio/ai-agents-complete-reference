---
name: tomo-inbox-zero-sprint
description: Inbox zero sprint with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Inbox zero sprint — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
A timed sprint through connected email.

## What you provide
- Senders to prioritise and archive rules you set.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including senders to prioritise and archive rules you set.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A processed inbox and reply list.

## Guardrail
Verify before deleting; approval mechanics are not verified.

## Worked example

Illustrative, not a transcript. Situation: a thread with your manager has gone quiet for 5 days and a follow-up draft is due. The skill's job here: A timed sprint through connected email.

- **Input you send Tomo:** "Inbox zero sprint. I am giving you: Senders to prioritise and archive rules you set. Constraints: deadline Friday 8 January 2027, and draft first; do not send or write to any connected tool without my approval of the exact artefact. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A processed inbox and reply list. In this example that means an updated record (ticket, CRM, doc) you can open in the source system, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a polished summary whose key figure appears in no source document.

## Failure modes and recovery

- **Draft sent as final:** an unapproved draft reaches your manager. Recovery: draft-first is a hard gate; sending needs approval of the exact artefact.
- **Stale record:** the summary is right but the ticket/CRM still shows the old state. Recovery: close the loop in the source system, not only in chat.
- **Wrong audience:** internal detail is pasted into an external-facing draft. Recovery: state audience and exclusions in the brief; check recipients before approval.
- **Ignoring the caution above:** Verify before deleting; approval mechanics are not verified. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a processed inbox and reply list.
- [ ] Recipients, dates and totals match the source, not the summary.
- [ ] The source system (mail, ticket, doc, CRM) shows the final state with an owner and date.
- [ ] The read-back matches your inputs exactly: Senders to prioritise and archive rules you set.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Verify before deleting; approval mechanics are not verified.
- Person-research and background notes are limited to what the task legitimately needs.
- Secrets, codes and credentials never travel in drafts, tickets or summaries.
- Texts and connected data are processed on Mapo Labs' service and by AI model providers acting for it; authorised team members may review conversations (documented).

## Capability grounding

This skill relies on calendar and email connection, including Gmail via Google Workspace APIs (documented in the privacy policy); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

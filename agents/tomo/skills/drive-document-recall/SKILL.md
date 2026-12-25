---
name: tomo-drive-document-recall
description: Google Drive document recall with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Google Drive document recall — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Asking tomo about a connected drive document.

## What you provide
- Document name and the question you need answered.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including document name and the question you need answered.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
An answer you verify against the document.

## Guardrail
Do not connect documents containing other people's private data without permission.

## Worked example

Illustrative, not a transcript. Situation: your team asked for numbers that live in three systems and must agree with each other. The skill's job here: Asking tomo about a connected drive document.

- **Input you send Tomo:** "Google Drive document recall. I am giving you: Document name and the question you need answered. Constraints: deadline Saturday 30 January 2027, and draft first; do not send or write to any connected tool without my approval of the exact artefact. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** An answer you verify against the document. In this example that means an updated record (ticket, CRM, doc) you can open in the source system, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a polished summary whose key figure appears in no source document.

## Failure modes and recovery

- **Draft sent as final:** an unapproved draft reaches your team. Recovery: draft-first is a hard gate; sending needs approval of the exact artefact.
- **Stale record:** the summary is right but the ticket/CRM still shows the old state. Recovery: close the loop in the source system, not only in chat.
- **Wrong audience:** internal detail is pasted into an external-facing draft. Recovery: state audience and exclusions in the brief; check recipients before approval.
- **Ignoring the caution above:** Do not connect documents containing other people's private data without permission. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: an answer you verify against the document.
- [ ] The source system (mail, ticket, doc, CRM) shows the final state with an owner and date.
- [ ] Each load-bearing claim traces to a source you opened.
- [ ] The read-back matches your inputs exactly: Document name and the question you need answered.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Do not connect documents containing other people's private data without permission.
- Secrets, codes and credentials never travel in drafts, tickets or summaries.
- Client, employee and candidate data stays inside the systems and audiences it belongs to.
- STOP/START/HELP controls texting; disconnect Google/Health integrations you stop using.

## Capability grounding

This skill relies on Notion / Google Drive connections named in launch material (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

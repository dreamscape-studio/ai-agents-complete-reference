---
name: tomo-gmail-triage-by-text
description: Gmail triage by text with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Gmail triage by text — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Using connected gmail to surface what needs a reply.

## What you provide
- The senders or topics that matter this week.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including the senders or topics that matter this week.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A short list to act on, in your own mailbox.

## Guardrail
Google workspace data is documented as not used to train generalised models.

## Worked example

Illustrative, not a transcript. Situation: a hiring panel needs a decision-ready summary by Thursday 21 January 2027, built from 12 threads and documents. The skill's job here: Using connected gmail to surface what needs a reply.

- **Input you send Tomo:** "Gmail triage by text. I am giving you: The senders or topics that matter this week. Constraints: deadline Thursday 21 January 2027, and draft first; do not send or write to any connected tool without my approval of the exact artefact. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A short list to act on, in your own mailbox. In this example that means a draft/summary with source links for every load-bearing claim, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a polished summary whose key figure appears in no source document.

## Failure modes and recovery

- **Confident wrong summary:** fluent text, wrong date/name/total. Recovery: demand source links and re-check one claim at random each week.
- **Draft sent as final:** an unapproved draft reaches a hiring panel. Recovery: draft-first is a hard gate; sending needs approval of the exact artefact.
- **Stale record:** the summary is right but the ticket/CRM still shows the old state. Recovery: close the loop in the source system, not only in chat.
- **Ignoring the caution above:** Google workspace data is documented as not used to train generalised models. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a short list to act on, in your own mailbox.
- [ ] Each load-bearing claim traces to a source you opened.
- [ ] Recipients, dates and totals match the source, not the summary.
- [ ] The read-back matches your inputs exactly: The senders or topics that matter this week.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Google workspace data is documented as not used to train generalised models.
- Secrets, codes and credentials never travel in drafts, tickets or summaries.
- Client, employee and candidate data stays inside the systems and audiences it belongs to.
- Texts and connected data are processed on Mapo Labs' service and by AI model providers acting for it; authorised team members may review conversations (documented).

## Capability grounding

This skill relies on calendar and email connection, including Gmail via Google Workspace APIs (documented in the privacy policy); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

---
name: tomo-airtable-tracker-sync
description: Airtable tracker sync with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Airtable tracker sync — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Using airtable as structured backing for a goal.

## What you provide
- The table and fields that matter.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including the table and fields that matter.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A field map for check-ins.

## Guardrail
Integration depth is not verified; confirm what tomo can read or change.

## Worked example

Illustrative, not a transcript. Situation: your team asked for numbers that live in three systems and must agree with each other. The skill's job here: Using airtable as structured backing for a goal.

- **Input you send Tomo:** "Airtable tracker sync. I am giving you: The table and fields that matter. Constraints: deadline Thursday 21 January 2027, and draft first; do not send or write to any connected tool without my approval of the exact artefact. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A field map for check-ins. In this example that means an updated record (ticket, CRM, doc) you can open in the source system, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a polished summary whose key figure appears in no source document.

## Failure modes and recovery

- **Confident wrong summary:** fluent text, wrong date/name/total. Recovery: demand source links and re-check one claim at random each week.
- **Draft sent as final:** an unapproved draft reaches your team. Recovery: draft-first is a hard gate; sending needs approval of the exact artefact.
- **Stale record:** the summary is right but the ticket/CRM still shows the old state. Recovery: close the loop in the source system, not only in chat.
- **Ignoring the caution above:** Integration depth is not verified; confirm what tomo can read or change. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a field map for check-ins.
- [ ] Each load-bearing claim traces to a source you opened.
- [ ] Recipients, dates and totals match the source, not the summary.
- [ ] The read-back matches your inputs exactly: The table and fields that matter.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Integration depth is not verified; confirm what tomo can read or change.
- Secrets, codes and credentials never travel in drafts, tickets or summaries.
- Client, employee and candidate data stays inside the systems and audiences it belongs to.
- STOP/START/HELP controls texting; disconnect Google/Health integrations you stop using.

## Capability grounding

This skill relies on Airtable named as a third-party integration in the terms (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

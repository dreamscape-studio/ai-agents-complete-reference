---
name: tomo-web-search-by-text
description: Web search by text with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Web search by text — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Asking tomo to search the web from a text thread.

## What you provide
- The question and how current the answer must be.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including the question and how current the answer must be.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
An answer with sources to check.

## Guardrail
Verify prices, times, and availability at the primary source.

## Worked example

Illustrative, not a transcript. Situation: a thread with your team has gone quiet for 12 days and a follow-up draft is due. The skill's job here: Asking tomo to search the web from a text thread.

- **Input you send Tomo:** "Web search by text. I am giving you: The question and how current the answer must be. Constraints: deadline Thursday 21 January 2027, and draft first; do not send or write to any connected tool without my approval of the exact artefact. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** An answer with sources to check. In this example that means a draft/summary with source links for every load-bearing claim, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a polished summary whose key figure appears in no source document.

## Failure modes and recovery

- **Wrong audience:** internal detail is pasted into an external-facing draft. Recovery: state audience and exclusions in the brief; check recipients before approval.
- **Confident wrong summary:** fluent text, wrong date/name/total. Recovery: demand source links and re-check one claim at random each week.
- **Draft sent as final:** an unapproved draft reaches your team. Recovery: draft-first is a hard gate; sending needs approval of the exact artefact.
- **Ignoring the caution above:** Verify prices, times, and availability at the primary source. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: an answer with sources to check.
- [ ] Recipients, dates and totals match the source, not the summary.
- [ ] The source system (mail, ticket, doc, CRM) shows the final state with an owner and date.
- [ ] The read-back matches your inputs exactly: The question and how current the answer must be.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Verify prices, times, and availability at the primary source.
- Person-research and background notes are limited to what the task legitimately needs.
- Secrets, codes and credentials never travel in drafts, tickets or summaries.
- STOP/START/HELP controls texting; disconnect Google/Health integrations you stop using.

## Capability grounding

This skill relies on web search (documented via official descriptions in secondary reporting; depth NOT VERIFIED); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

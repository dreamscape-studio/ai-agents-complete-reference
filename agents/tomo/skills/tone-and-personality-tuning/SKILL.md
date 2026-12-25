---
name: tomo-tone-and-personality-tuning
description: Tone and personality tuning with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Tone and personality tuning — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Choosing how direct tomo's nudges should be.

## What you provide
- Examples of nudges that help vs annoy.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including examples of nudges that help vs annoy.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A tone setting tomo can confirm.

## Guardrail
Firm is fine; harassment or shaming is not a coaching style.

## Worked example

Illustrative, not a transcript. Situation: a savings habit broke after 4 days and needs a restart rule, not a guilt trip. The skill's job here: Choosing how direct tomo's nudges should be.

- **Input you send Tomo:** "Tone and personality tuning. I am giving you: Examples of nudges that help vs annoy. Constraints: start/review date Thursday 21 January 2027, and check in at the agreed cadence only, and pause immediately if I say pause. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A tone setting tomo can confirm. In this example that means a weekly review note: kept, shrunk or dropped, with the evidence, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a streak that stays "alive" because misses were quietly forgiven after the fact.

## Failure modes and recovery

- **Oversized start:** the daily minimum is set for your best day, so normal days fail. Recovery: shrink to a bad-day size; consistency beats intensity here.
- **Check-in fatigue:** messages arrive at the wrong time and get ignored. Recovery: move timing, cut frequency, or change proof format before quitting the goal.
- **Memory error compounding:** the agent remembers the wrong target/cadence and every check-in repeats it. Recovery: read-back at setup and correct immediately, in the same thread.
- **Ignoring the caution above:** Firm is fine; harassment or shaming is not a coaching style. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a tone setting tomo can confirm.
- [ ] After one week there is a keep/shrink/drop decision based on evidence.
- [ ] The tally matches the proof you actually sent, misses included.
- [ ] The read-back matches your inputs exactly: Examples of nudges that help vs annoy.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Firm is fine; harassment or shaming is not a coaching style.
- Accountability is opt-in and revocable; pausing check-ins must be one message, no argument.
- Proof photos/screenshots are cropped/redacted so they do not leak balances, addresses or other people.
- STOP/START/HELP controls texting; disconnect Google/Health integrations you stop using.

## Capability grounding

This skill relies on text-first chat with goal memory and proactive check-ins about habits and progress (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

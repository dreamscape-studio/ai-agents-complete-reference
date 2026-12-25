---
name: tomo-team-standup-by-text
description: Team standup by text with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Team standup by text — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
A lightweight standup in a group chat.

## What you provide
- Yesterday, today, blockers format.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including yesterday, today, blockers format.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
A daily summary thread.

## Guardrail
Work confidentiality rules still apply in group chats.

## Worked example

Illustrative, not a transcript. Situation: your project team need one plan for Thursday 21 January 2027 and replies are scattered across 12 threads. The skill's job here: A lightweight standup in a group chat.

- **Input you send Tomo:** "Team standup by text. I am giving you: Yesterday, today, blockers format. Constraints: deadline Thursday 21 January 2027, and do not enrol anyone or share anything private with the group without explicit agreement. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** A daily summary thread. In this example that means a tally/plan every member can see and correct, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a summary that reports consensus where two members never replied.

## Failure modes and recovery

- **One voice dominates:** the loudest member's preference becomes "the group decision". Recovery: collect inputs separately before summarising.
- **Assumed consent:** members are enrolled in check-ins or a plan they never agreed to. Recovery: explicit opt-in per person, and an easy opt-out that actually stops messages.
- **Private leak into group:** something you said privately surfaces in the group thread. Recovery: keep private matters in private threads; assume group replies are visible to all.
- **Ignoring the caution above:** Work confidentiality rules still apply in group chats. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a daily summary thread.
- [ ] Every named person actually agreed, in a message you can point to.
- [ ] The summary/tally matches the thread, including who did not reply.
- [ ] The read-back matches your inputs exactly: Yesterday, today, blockers format.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Work confidentiality rules still apply in group chats.
- Health, money and relationship details about a member never belong in the group summary.
- Anyone can leave or opt out without having to justify it to the group.
- STOP/START/HELP controls texting; disconnect Google/Health integrations you stop using.

## Capability grounding

This skill relies on text-first chat with goal memory and proactive check-ins about habits and progress (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: whether group memories can surface in private chats (and vice versa) is a documented risk, and exact controls are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

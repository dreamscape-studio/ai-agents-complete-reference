---
name: tomo-group-study-sessions
description: Group study sessions with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Group study sessions — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Scheduling study sessions around busy times.

## What you provide
- Subjects, session length, and candidate evenings.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including subjects, session length, and candidate evenings.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
Agreed sessions with a rotating host.

## Guardrail
Participants under 18 need parent/guardian permission.

## Worked example

Illustrative, not a transcript. Situation: a study group need one plan for Friday 8 January 2027 and replies are scattered across 4 threads. The skill's job here: Scheduling study sessions around busy times.

- **Input you send Tomo:** "Group study sessions. I am giving you: Subjects, session length, and candidate evenings. Constraints: deadline Friday 8 January 2027, and do not enrol anyone or share anything private with the group without explicit agreement. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** Agreed sessions with a rotating host. In this example that means a tally/plan every member can see and correct, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a summary that reports consensus where two members never replied.

## Failure modes and recovery

- **One voice dominates:** the loudest member's preference becomes "the group decision". Recovery: collect inputs separately before summarising.
- **Assumed consent:** members are enrolled in check-ins or a plan they never agreed to. Recovery: explicit opt-in per person, and an easy opt-out that actually stops messages.
- **Private leak into group:** something you said privately surfaces in the group thread. Recovery: keep private matters in private threads; assume group replies are visible to all.
- **Ignoring the caution above:** Participants under 18 need parent/guardian permission. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: agreed sessions with a rotating host.
- [ ] Every named person actually agreed, in a message you can point to.
- [ ] The summary/tally matches the thread, including who did not reply.
- [ ] The read-back matches your inputs exactly: Subjects, session length, and candidate evenings.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Participants under 18 need parent/guardian permission.
- Group members did not consent to an agent by being in a thread with you; identify the agent and keep messages few.
- Health, money and relationship details about a member never belong in the group summary.
- A group chat is not private: Tomo receives everything in it and replies are visible to all participants.

## Capability grounding

This skill relies on group chats it can join or start at your request, with replies visible to all participants (documented in terms/privacy policy); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: whether group memories can surface in private chats (and vice versa) is a documented risk, and exact controls are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

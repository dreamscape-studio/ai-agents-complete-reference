---
name: tomo-group-dinner-planning
description: Group dinner planning with Tomo, the text-message personal AI by Mapo Labs, Inc.
---

# Group dinner planning — Tomo skills

[Back to skills index](../README.md) | [Tomo overview](../../README.md) | [Sources](../../sources.md)

> Unofficial, original guidance checked 2026-12-25. Grounded in documented Tomo capabilities; anything unconfirmed is marked NOT VERIFIED.

## Use case
Settling a dinner plan in an iMessage group.

## What you provide
- Date options, budget, and dietary needs people volunteer.
- Any deadline, time zone, or cadence that changes the answer.
- What must stay private, especially if a group chat is involved.

## Workflow
1. Text Tomo the goal or request in one message, including date options, budget, and dietary needs people volunteer.
2. Ask Tomo to repeat back what it understood and what it will remember.
3. Correct anything wrong immediately; memory errors compound in check-ins.
4. Agree the check-in cadence and the proof you will send back (a number, a photo, or a done/not-done reply).
5. Review after one week: keep, shrink, or drop the arrangement based on evidence.

## Expected output
One chosen plan with an owner for booking.

## Guardrail
Every participant sees tomo's replies; do not post private details.

## Worked example

Illustrative, not a transcript. Situation: a shared goal with four friends starts on Saturday 30 January 2027 and not everyone has agreed to the check-ins. The skill's job here: Settling a dinner plan in an iMessage group.

- **Input you send Tomo:** "Group dinner planning. I am giving you: Date options, budget, and dietary needs people volunteer. Constraints: deadline Saturday 30 January 2027, and do not enrol anyone or share anything private with the group without explicit agreement. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back.
- **Output you should get back:** One chosen plan with an owner for booking. In this example that means one summary naming who agreed to what, with dissent recorded, visible to the group, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a summary that reports consensus where two members never replied.

## Failure modes and recovery

- **Assumed consent:** members are enrolled in check-ins or a plan they never agreed to. Recovery: explicit opt-in per person, and an easy opt-out that actually stops messages.
- **Private leak into group:** something you said privately surfaces in the group thread. Recovery: keep private matters in private threads; assume group replies are visible to all.
- **Silent-member miscount:** non-replies are counted as yes. Recovery: tallies name who responded; silence is recorded as silence.
- **Ignoring the caution above:** Every participant sees tomo's replies; do not post private details. Recovery: turn that caution into a written standing rule before the next run, and check the next output specifically against it.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: one chosen plan with an owner for booking.
- [ ] The summary/tally matches the thread, including who did not reply.
- [ ] Nothing private from a 1:1 thread appears in the group output.
- [ ] The read-back matches your inputs exactly: Date options, budget, and dietary needs people volunteer.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Every participant sees tomo's replies; do not post private details.
- Health, money and relationship details about a member never belong in the group summary.
- Anyone can leave or opt out without having to justify it to the group.
- Texts and connected data are processed on Mapo Labs' service and by AI model providers acting for it; authorised team members may review conversations (documented).

## Capability grounding

This skill relies on group chats it can join or start at your request, with replies visible to all participants (documented in terms/privacy policy); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: whether group memories can surface in private chats (and vice versa) is a documented risk, and exact controls are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Skill notes
- Trigger: start this when the situation above first appears, not after motivation fades.
- Success signal: you reply to check-ins with evidence for seven consecutive days.
- Failure signal: you start ignoring texts; shrink the action or change timing before quitting.

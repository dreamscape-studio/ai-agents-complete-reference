# Group dinner planning — Tomo prompts

[Back to prompts index](README.md) | [Tomo overview](../README.md) | [Sources](../sources.md)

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

## Copy-ready prompt
```text
Tomo, help me with this: [describe]. Context: [details]. Remember: [facts]. Check in with me [cadence] and ask for [proof]. If I miss twice, suggest a smaller version instead of repeating the same nudge.
```
Adapt the bracketed parts; keep the proof request concrete.

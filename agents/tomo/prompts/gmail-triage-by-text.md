# Gmail triage by text — Tomo prompts

[Back to prompts index](README.md) | [Tomo overview](../README.md) | [Sources](../sources.md)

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

## Copy-ready prompt
```text
Tomo, help me with this: [describe]. Context: [details]. Remember: [facts]. Check in with me [cadence] and ask for [proof]. If I miss twice, suggest a smaller version instead of repeating the same nudge.
```
Adapt the bracketed parts; keep the proof request concrete.

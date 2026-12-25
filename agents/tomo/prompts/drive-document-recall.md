# Google Drive document recall — Tomo prompts

[Back to prompts index](README.md) | [Tomo overview](../README.md) | [Sources](../sources.md)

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

## Copy-ready prompt
```text
Tomo, help me with this: [describe]. Context: [details]. Remember: [facts]. Check in with me [cadence] and ask for [proof]. If I miss twice, suggest a smaller version instead of repeating the same nudge.
```
Adapt the bracketed parts; keep the proof request concrete.

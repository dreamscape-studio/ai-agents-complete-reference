# Stop and Report Boundary

[Rene overview](../README.md) | [Prompts](README.md)

A hard boundary prompt: stop and report instead of improvising past a limit.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

## Purpose

A hard boundary prompt: stop and report instead of improvising past a limit. Written for a text thread with Rene; replace bracketed parts and keep the approval gate.

## Copy-ready prompt

```text
A hard boundary prompt: stop and report instead of improvising past a limit. Details: [dates/times with timezone], [people involved], [constraints]. Use my connected calendar. Show me the result before sending, booking, or scheduling anything, and flag anything you are unsure about instead of guessing.
```

## Variations

- Shorter: drop the details sentence when Rene already has the context in this thread, but keep the approval sentence.
- Stricter: add 'If anything is ambiguous, ask one question and stop.'
- Focused: limit scope to calendar only and ask for the rest in a second message.

## Check the reply

- Concrete slots with timezone labels and buffer assumptions stated.
- Times carry timezone labels.
- Nothing was sent or scheduled without your yes.
- Uncertainties are flagged, not smoothed over.

## Common failure

Quoting free time that vanishes once travel and transition buffers are added.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.

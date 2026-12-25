# Export Everything Request

[Rene overview](../README.md) | [Prompts](README.md)

List everything needed if the service closed tomorrow, with revocation paths.

This uses Rene's documented surface: connected calendar, chosen Apple Health categories, and email, notes, reminders, travel changes, and follow-ups per its FAQ.

## Purpose

List everything needed if the service closed tomorrow, with revocation paths. Written for a text thread with Rene; replace bracketed parts and keep the approval gate.

## Copy-ready prompt

```text
List everything needed if the service closed tomorrow, with revocation paths. Details: [dates/times with timezone], [people involved], [constraints]. Use my connected calendar. Show me the result before sending, booking, or scheduling anything, and flag anything you are unsure about instead of guessing.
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

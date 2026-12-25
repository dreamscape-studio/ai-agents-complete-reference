# Appointment Reminder Chain

[Rene overview](../README.md) | [Prompts](README.md)

Reminder chain ending at departure time with documents listed.

This uses Rene's documented surface: connected calendar, chosen Apple Health categories, and email, notes, reminders, travel changes, and follow-ups per its FAQ.

## Purpose

Reminder chain ending at departure time with documents listed. Written for a text thread with Rene; replace bracketed parts and keep the approval gate.

## Copy-ready prompt

```text
Reminder chain ending at departure time with documents listed. Details: [dates/times with timezone], [people involved], [constraints]. Use my connected calendar. Show me the result before sending, booking, or scheduling anything, and flag anything you are unsure about instead of guessing.
```

## Variations

- Shorter: drop the details sentence when Rene already has the context in this thread, but keep the approval sentence.
- Stricter: add 'If anything is ambiguous, ask one question and stop.'
- Focused: limit scope to reminder only and ask for the rest in a second message.

## Check the reply

- The chain timings, wording, and stop condition.
- Times carry timezone labels.
- Nothing was sent or scheduled without your yes.
- Uncertainties are flagged, not smoothed over.

## Common failure

Reminder chains that nag identically until they are muted and then missed when it matters.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.

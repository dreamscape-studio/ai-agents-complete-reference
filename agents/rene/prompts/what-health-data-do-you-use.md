# What Health Data Do You Use?

[Rene overview](../README.md) | [Prompts](README.md)

Ask Rene to list exactly which Apple Health categories it can access and what each is used for.

Rene is reached by text — Messages, WhatsApp, or Telegram — so this works best as a short, explicit exchange rather than a long document.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## Purpose

Ask Rene to list exactly which Apple Health categories it can access and what each is used for. Written for a text thread with Rene; replace bracketed parts and keep the approval gate.

## Copy-ready prompt

```text
Ask Rene to list exactly which Apple Health categories it can access and what each is used for. Details: [dates/times with timezone], [people involved], [constraints]. Use my connected calendar and only the Apple Health categories I chose to share, in general scheduling terms. Show me the result before sending, booking, or scheduling anything, and flag anything you are unsure about instead of guessing.
```

## Variations

- Shorter: drop the details sentence when Rene already has the context in this thread, but keep the approval sentence.
- Stricter: add 'If anything is ambiguous, ask one question and stop.'
- Focused: limit scope to health only and ask for the rest in a second message.

## Check the reply

- A consent register entry with purpose and review date.
- Times carry timezone labels.
- Nothing was sent or scheduled without your yes.
- Uncertainties are flagged, not smoothed over.

## Common failure

Sharing every category because setup offered it, long after the purpose changed.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.

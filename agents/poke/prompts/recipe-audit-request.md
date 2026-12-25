# Poke — Recipe Audit Request

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../README.md](../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Audit all active Recipes: last run, value, noise.

## The prompt

```text
Audit all active Recipes: last run, value, noise. Inputs: Active Recipe list.
Ask last-run and message count per Recipe. Flag silent or noisy ones. Recommend keep, tune, or kill. Confirm before deleting any.
Guardrail: Deleting a watch you still need is its own failure.
Ask me before spending, sending, or booking. Mark anything unconfirmed NOT VERIFIED.
```

## Expected output

A lean automation set.

## Before sending

Replace every bracketed or generic input with your real dates, names, and ceilings. Delete any line that does not apply rather than leaving it vague.

[Category index](README.md) | [Poke overview](../README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

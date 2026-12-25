# Poke — Deadline Extraction From Email

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Pull real deadlines out of long mail threads and turn them into dated reminders.

## When to use it

Use this skill when: pull real deadlines out of long mail threads and turn them into dated reminders.

## Inputs to give Poke

Thread, which dates are hard vs tentative

## Method

1. Ask for every date with its source sentence.
2. Mark hard, soft, and mentioned-only dates.
3. Create reminders only for hard dates.
4. Confirm timezone for anything same-day.

## Guardrail

A date mentioned in passing is not a deadline; demand the quoting sentence.

## Done when

Reminders tied to evidence in the thread.

## Copy-ready starter

```text
Help me with: deadline extraction from email. Inputs: Thread, which dates are hard vs tentative. Ask me before spending, sending, or booking anything. Report back with: reminders tied to evidence in the thread.
```

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

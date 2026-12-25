# Poke — Duplicate Alert Detection

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Stop the same event alerting you from email, calendar, and a Recipe at once.

## When to use it

Use this skill when: stop the same event alerting you from email, calendar, and a Recipe at once.

## Inputs to give Poke

Your alert sources, preferred single source per event type

## Method

1. List where duplicates appear.
2. Assign one owner source per event type.
3. Ask Poke to merge same-event alerts.
4. Keep the earliest warning, drop echoes.

## Guardrail

Deduping must never drop a changed time disguised as a repeat.

## Done when

One alert per real event.

## Copy-ready starter

```text
Help me with: duplicate alert detection. Inputs: Your alert sources, preferred single source per event type. Ask me before spending, sending, or booking anything. Report back with: one alert per real event.
```

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

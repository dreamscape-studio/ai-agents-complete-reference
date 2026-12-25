# Poke — Recipe Failure Alerts

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Make failed automations report themselves instead of silently stopping.

## When to use it

Use this skill when: make failed automations report themselves instead of silently stopping.

## Inputs to give Poke

Each Recipe, expected cadence, failure message format

## Method

1. Ask for a heartbeat or last-run line in digests.
2. Define 'silent for too long' per Recipe.
3. Require error text, not 'something went wrong'.
4. Decide retry vs stop per Recipe.

## Guardrail

A watch that died quietly is worse than no watch.

## Done when

Failures you learn about the same day.

## Copy-ready starter

```text
Help me with: recipe failure alerts. Inputs: Each Recipe, expected cadence, failure message format. Ask me before spending, sending, or booking anything. Report back with: failures you learn about the same day.
```

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

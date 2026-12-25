# Poke — Proactive Trigger Design

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Design triggers that fire on meaningful change, not on any activity in a connected account.

## When to use it

Use this skill when: design triggers that fire on meaningful change, not on any activity in a connected account.

## Inputs to give Poke

Event worth interrupting for, threshold, expiry

## Method

1. Write the trigger as 'message me when X crosses Y'.
2. Add a cooldown so it cannot repeat hourly.
3. Set an expiry or review date.
4. Test against last week's data mentally.

## Guardrail

If you cannot state the threshold, you want a digest, not an alert.

## Done when

Proactive messages you are glad to receive.

## Copy-ready starter

```text
Help me with: proactive trigger design. Inputs: Event worth interrupting for, threshold, expiry. Ask me before spending, sending, or booking anything. Report back with: proactive messages you are glad to receive.
```

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

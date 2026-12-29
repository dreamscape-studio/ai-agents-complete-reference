# Poke — Errand Brief: Order

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../README.md](../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Brief a human order errand with substitution rules.

## The prompt

```text
Brief a human order errand with substitution rules. Inputs: Items, equivalents, total cap, window.
Must-match vs flexible items. Cap includes delivery and tip. Substitution authority per item. Itemised receipt required.
Guardrail: Poke does not check out; human order details NOT VERIFIED.
Ask me before spending, sending, or booking. Mark anything unconfirmed NOT VERIFIED.
```

## Expected output

Orders matching list and cap.

## Before sending

Replace every bracketed or generic input with your real dates, names, and ceilings. Delete any line that does not apply rather than leaving it vague.

[Category index](README.md) | [Poke overview](../README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

## Copy-ready prompt

```text
Help me with errand brief order.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

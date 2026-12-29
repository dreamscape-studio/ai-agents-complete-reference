# Poke — Errand Cost Estimate Request

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../README.md](../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Estimate errand cost in credits and expenses before approving.

## The prompt

```text
Estimate errand cost in credits and expenses before approving. Inputs: Errand description, ceiling.
Estimate credits and cash separately. Name what could raise cost. Approve a cap, not an estimate. Require itemised actuals after.
Guardrail: Top-ups count toward your ceiling.
Ask me before spending, sending, or booking. Mark anything unconfirmed NOT VERIFIED.
```

## Expected output

No surprise errand bills.

## Before sending

Replace every bracketed or generic input with your real dates, names, and ceilings. Delete any line that does not apply rather than leaving it vague.

[Category index](README.md) | [Poke overview](../README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

## Copy-ready prompt

```text
Help me with errand cost estimate.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

# Poke — Sensitive Topic Exclusion Request

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../README.md](../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Exclude named topics/senders from all digests and briefs.

## The prompt

```text
Exclude named topics/senders from all digests and briefs. Inputs: Topics, senders, keywords.
Apply to digests and briefs. Test with next digest. Check subject-line leakage. Confirm rule readback.
Guardrail: Exclusions can leak via formatting; verify.
Ask me before spending, sending, or booking. Mark anything unconfirmed NOT VERIFIED.
```

## Expected output

Sensitive matters stay private.

## Before sending

Replace every bracketed or generic input with your real dates, names, and ceilings. Delete any line that does not apply rather than leaving it vague.

[Category index](README.md) | [Poke overview](../README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

## Copy-ready prompt

```text
Help me with sensitive topic exclusion.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

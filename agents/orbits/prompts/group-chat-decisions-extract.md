# Group Chat Decisions Extract — Orbits prompt

[Orbits overview](../README.md) | [Prompts index](README.md) | [Sources](../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Focus

Mine the family chat for decisions.

## Ready-to-copy prompt

```text
Bit, extract decisions from this group chat: what, who, when. Propose Home items for approval and list anything ambiguous instead of guessing.
```

## Why it is shaped this way

Group chat capture with ambiguity surfaced. Replace bracketed parts with real names, dates and budgets. Keep the approval sentence; removing it turns a proposal workflow into unsupervised action, which official documentation does not promise.

## After Bit replies

- Check date, owner, visibility (Home or You) and cost before approving.
- Confirm the created item in the Orbits app, not only in chat or text.
- Correct errors explicitly so the household pattern is visible next time.

## Orbits notes

- Assistant: Bit, reached in the Orbits app, by direct text from a registered number, or in a family group chat.
- Shared items live in Home; private items live in You. Confirm visibility before approving proposals.
- Keep approval gates for spending, bookings, outward messages and other members' commitments. Scope beyond documented capabilities is NOT VERIFIED.

## Copy-ready prompt

```text
Help me with group chat decisions extract.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

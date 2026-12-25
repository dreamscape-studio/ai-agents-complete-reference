# Pally — Bank Review Prompt

[Pally overview](../README.md) | [Prompts](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Review read-only bank activity for surprises.

## Copy-ready prompt

Replace bracketed parts. Keep the approval gate; it is the point of the prompt.

```text
Bank Review: Review read-only bank activity for surprises.
- Flag unusual charges, duplicates and upcoming large debits
- State amount, date and merchant for each
- Make no payment or transfer of any kind
- Tell me which flags you are unsure about
Constraints: [dates/times, budget ceiling, people who may be contacted].
Ask me before paying, booking, cancelling or sending anything in my name.
When done, send: flagged charges with amounts and uncertainty stated.
If something is unknown, say so instead of guessing.
```

## Stricter variant

Add this line when money or other people are involved:

```text
Show me the exact total, recipient and terms first, and wait for my explicit yes quoting them. If anything changes after my yes, ask again from scratch.
```

## Follow-ups worth sending

- "What did you rely on for that answer? Link the source or quote the message."
- "What is still open, and what do you need from me?"
- "Repeat back the standing rule you applied here."

## What a good reply contains

Flagged charges with amounts and uncertainty stated. Anything less is a progress note, not completion.

## Pally-specific note

Trusted Pals coordination with other users' Pally assistants is documented. Coordination shares plans across people, so agree what may be shared before the assistants start negotiating on your behalf.

## Watch out

A review drifting into payment instructions.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

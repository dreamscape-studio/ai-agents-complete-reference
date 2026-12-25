# Pally — Household Admin Prompt

[Pally overview](../README.md) | [Prompts](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Delegate one household admin task end to end.

## Copy-ready prompt

Replace bracketed parts. Keep the approval gate; it is the point of the prompt.

```text
Household Admin: Delegate one household admin task end to end.
- Handle the task I describe within the budget I set
- Call or message the provider using only facts I listed
- Approve any spend with me before committing
- Send confirmation and cost when done
Constraints: [dates/times, budget ceiling, people who may be contacted].
Ask me before paying, booking, cancelling or sending anything in my name.
When done, send: confirmation and cost in the thread.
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

Confirmation and cost in the thread. Anything less is a progress note, not completion.

## Pally-specific note

Web bookings and purchases are documented with confirmation for unapproved actions. Keep that gate explicit in every instruction: totals, fees, cancellation terms and evidence before any payment.

## Watch out

Providers given more personal detail than needed.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

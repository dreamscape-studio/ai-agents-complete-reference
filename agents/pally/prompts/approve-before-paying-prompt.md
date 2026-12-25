# Pally — Approve Before Paying Prompt

[Pally overview](../README.md) | [Prompts](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Force a clean approval request before money moves.

## Copy-ready prompt

Replace bracketed parts. Keep the approval gate; it is the point of the prompt.

```text
Approve Before Paying: Force a clean approval request before money moves.
- Show seller, exact total, delivery or service date and return terms
- State whether any merchant fee is included in the total
- Wait for my explicit yes quoting that total
- If the total changes, ask again from scratch
Constraints: [dates/times, budget ceiling, people who may be contacted].
Ask me before paying, booking, cancelling or sending anything in my name.
When done, send: an approval request you can verify in under a minute.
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

An approval request you can verify in under a minute. Anything less is a progress note, not completion.

## Pally-specific note

Pally has its own phone number and email address and can place outbound calls to businesses, documented as included in the free core. A call is still an action in your name: script it, bound it, and demand a report of who said what.

## Watch out

Approving a summary while the charged total differs.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

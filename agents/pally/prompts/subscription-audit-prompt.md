# Pally — Subscription Audit Prompt

[Pally overview](../README.md) | [Prompts](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Find subscriptions worth cancelling.

## Copy-ready prompt

Replace bracketed parts. Keep the approval gate; it is the point of the prompt.

```text
Subscription Audit: Find subscriptions worth cancelling.
- Review my read-only bank activity and email receipts for recurring charges
- List amount, renewal date and last evidence of use
- Propose cancel, keep or downgrade for each
- Cancel nothing without my approval per item
Constraints: [dates/times, budget ceiling, people who may be contacted].
Ask me before paying, booking, cancelling or sending anything in my name.
When done, send: a recurring-charges list with renewal dates.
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

A recurring-charges list with renewal dates. Anything less is a progress note, not completion.

## Pally-specific note

Pally VIP at $1,000/month or $10,000/year is invitation-only and its current availability is NOT VERIFIED; older $25 Pro and $100 Max listings are discontinued. Do not plan around a tier you cannot buy.

## Watch out

Cancelling a shared or annual plan mid-term by mistake.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

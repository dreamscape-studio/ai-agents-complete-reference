# Pally — Booking Options Prompt

[Pally overview](../README.md) | [Prompts](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Get comparable booking options before any commitment.

## Copy-ready prompt

Replace bracketed parts. Keep the approval gate; it is the point of the prompt.

```text
Booking Options: Get comparable booking options before any commitment.
- Find three options matching my dates, party and budget ceiling
- Show total price including all fees and taxes for each
- State cancellation terms and the direct-booking total beside yours
- Do not book anything yet
Constraints: [dates/times, budget ceiling, people who may be contacted].
Ask me before paying, booking, cancelling or sending anything in my name.
When done, send: three totals with terms and direct-price comparison.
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

Three totals with terms and direct-price comparison. Anything less is a progress note, not completion.

## Pally-specific note

Cloud Mac is an optional $95/month add-on: an always-on Mac signed in to your Apple Account, documented for terminal and iMessage access and website tasks that need a real Mac session. It also means trusting Pally with that Apple Account on a Pally-operated machine.

## Watch out

Options whose totals exclude fees that appear at checkout.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

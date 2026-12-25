---
name: pally-merchant-fee-check
description: Interrogate how a free assistant's bookings are paid for. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Merchant-Fee and Funding-Model Check

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Interrogate how a free assistant's bookings are paid for. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Ask Pally directly whether the merchant pays a fee on this booking.
2. Compare the agent total with the direct total for the identical item.
3. Ask whether ranking of options is affected by commercial arrangements.
4. Treat evasive answers as a cost and prefer direct booking for large sums.

## Message to send

```text
Please handle this: Interrogate how a free assistant's bookings are paid for. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Web bookings and purchases are documented with confirmation for unapproved actions. Keep that gate explicit in every instruction: totals, fees, cancellation terms and evidence before any payment.

## Evidence of done

A written answer on fees, or a decision to book direct. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Assuming free means no one pays; if the funding model is NOT VERIFIED, verify price yourself.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

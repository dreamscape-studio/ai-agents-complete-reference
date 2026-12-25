# Invoice match check — Instinct prompt

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when matching an invoice to the agreed quote before payment. It is grounded in Instinct's documented surfaces: conversational errands by text and phone, restaurant and travel handling, rescheduling, bill sorting and payment after approval, and connected email, calendar, documents and shopping apps. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for matching an invoice to the agreed quote before payment in one sentence, with deadline and timezone
- Source records or links Instinct should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the match record with differences will be filed outside Instinct

## Copy-ready prompt

```text
Help me with matching an invoice to the agreed quote before payment. Work from the inputs I provide and flag gaps instead of guessing. Stay within [ceiling] and finish by [deadline with timezone]. Stop and ask me before paying unmatched invoices. When done, give me the match record with differences with the source evidence I can check in under a minute. If nothing fits, report the closest options instead of proceeding.
```

## Steps

1. Replace every bracketed field for matching an invoice to the agreed quote before payment; delete options that do not apply rather than leaving ambiguity.
2. Confirm the ceiling, dates with timezone, and stop point match your standing rules before sending.
3. Send the prompt unchanged in structure, keeping its approval gate even for familiar task types.
4. Check the reply's evidence against the source, especially totals, dates and names.
5. File the match record with differences and note any wording change that made the result better, for reuse.

## Approval gate

Stop and get an explicit yes before paying unmatched invoices. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the match record with differences exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.
- Whether Instinct supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is paying unmatched invoices; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Instinct prompts](README.md)
- [Instinct overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)

# Profile rebuild cost decision — Fyxer

[Fyxer reference](../README.md) | [cost models index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Decide when a paid profile rebuild is worth its credits versus correcting tone through draft edits.

## Inputs

- rebuild price
- tone error rate

## Steps

1. Write the unit economics first: cost per profile rebuild decision note, per user, and per month at real volumes.
2. Use the dated pricing snapshot, then confirm current figures in-product before deciding.
3. Model three volumes (quiet, normal, peak) because agent costs scale with use, not seats alone.
4. Include human review time; an agent that saves drafting but adds checking may not save money.
5. Set the ceiling and the alert threshold before the first paid month, not after the first bill.

## Model skeleton

| Line | Your figure | Source |
|---|---|---|
| Subscription (seats x tier price) |  | Dated pricing snapshot, confirmed in-product |
| Variable usage at normal volume |  | Usage export or credit table |
| Variable usage at peak volume |  | Peak-month estimate, stated as such |
| Human review time (hours x rate) |  | Timed sample, not a guess |
| Top-ups and agent-made purchases |  | Receipts kept outside the product |
| Total cost per artefact |  | Total divided by artefacts produced |

## Approval gate

The seat owner approves the credit budget in advance using the dated credit table in pricing-and-limits.md (sorting 0.2 per email, recording 1 per minute, chat 20 per message, Flow run 5). Re-check the balance after the first run, not at month end.

## Evidence of completion

- The profile rebuild decision note exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the profile rebuild decision note were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final profile rebuild decision note are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Credit prices and plan allowances are the 2026-12-25 snapshot; launch offers expire and pooled Team credits can be drained by one heavy user.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

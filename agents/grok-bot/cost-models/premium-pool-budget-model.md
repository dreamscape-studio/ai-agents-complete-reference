# Premium pool budget model — Grok Bot

[Grok Bot reference](../README.md) | [cost models index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Model Premium weekly pool use across Bots, routines, and other Grok activity.

## Inputs

- usage history
- Bot list

## Steps

1. Write the unit economics first: cost per Premium pool model, per user, and per month at real volumes.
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

The subscription owner approves tier changes and top-ups. Bot use draws from a shared weekly usage pool that other Grok activity can consume, so check the pool before long routines.

## Evidence of completion

- The Premium pool model exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the Premium pool model were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final Premium pool model are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- No free or Plus access to Grok Bot; Premium, Super, and Ultra prices are the 2026-12-25 snapshot and tax is excluded.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

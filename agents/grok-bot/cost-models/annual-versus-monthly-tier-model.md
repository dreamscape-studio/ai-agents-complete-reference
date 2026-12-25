# Annual versus monthly tier model — Grok Bot

[Grok Bot reference](../README.md) | [cost models index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Compare annual and monthly tier billing with churn and usage risk.

## Inputs

- tier prices
- usage forecast

## Steps

1. Separate fixed subscription cost from variable usage cost in the billing term model.
2. Identify the two or three actions that dominate spend and model those precisely.
3. Price the waste: unused seats, unread automations, and retries nobody asked for.
4. Compare tiers on total cost at your volume, not on headline seat price.
5. Re-run the model after one real billing cycle and replace estimates with actuals.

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

- The billing term model exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the billing term model were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final billing term model are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- No free or Plus access to Grok Bot; Premium, Super, and Ultra prices are the 2026-12-25 snapshot and tax is excluded.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

# Top-up decision model — Grok Bot

[Grok Bot reference](../README.md) | [cost models index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Decide top-ups versus waiting for pool refresh with deadline costs stated.

## Inputs

- pool status
- deadline list

## Steps

1. State what the top-up decision note must save or earn to break even, in hours or revenue.
2. Count top-ups, overages, and the purchases the agent makes for you, not only the plan fee.
3. Stress-test the model at double volume and at the next tier up.
4. Decide who can authorise spend increases and how they are notified.
5. Keep receipts and usage exports outside the product so the model survives exit.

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

- The top-up decision note exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the top-up decision note were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final top-up decision note are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- No free or Plus access to Grok Bot; Premium, Super, and Ultra prices are the 2026-12-25 snapshot and tax is excluded.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

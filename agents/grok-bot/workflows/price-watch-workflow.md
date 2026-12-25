# Price watch workflow — Grok Bot

[Grok Bot reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

A Bot watches named prices and alerts only below ceiling with total cost shown.

## Inputs

- product list
- price ceilings

## Steps

1. Write the trigger, the price alert notes, and the stop condition in one paragraph before opening the named Bot.
2. Run the first pass supervised, with approvals on, on one real but low-risk case.
3. Check the price alert notes against the source material line by line; fix the instruction, not just the output.
4. Only then put it on its normal cadence, and log the first three runs with dates and corrections.
5. Review after two weeks: keep, narrow, or retire based on corrections per run, not on how smooth it felt.

## Approval gate

The subscription owner approves tier changes and top-ups. Bot use draws from a shared weekly usage pool that other Grok activity can consume, so check the pool before long routines.

## Evidence of completion

- The price alert notes exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the price alert notes were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final price alert notes are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- No free or Plus access to Grok Bot; Premium, Super, and Ultra prices are the 2026-12-25 snapshot and tax is excluded.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

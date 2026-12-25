# Usage pool history export — Grok Bot

[Grok Bot reference](../README.md) | [data exports index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Export pool usage history by Bot and week for tier decisions.

## Inputs

- usage history
- Bot list

## Steps

1. List exactly what must come out, in what format, and who will read the usage export report afterwards.
2. Export a small slice first and open it without the product to prove it is usable.
3. Check completeness arithmetically: counts, date ranges, and attachments, not spot checks.
4. Store the export outside the product with access limited to named people.
5. Record what does not export; that list is your lock-in, stated honestly.

## Export inventory

| Item | Format | Complete? | Stored at | Owner |
|---|---|---|---|---|
| Primary records |  | Counts reconciled |  |  |
| Attachments and media |  | Sample opened |  |  |
| Metadata (owners, dates, sources) |  |  |  |  |
| Settings, instructions, and automations |  |  |  |  |
| What does not export | n/a | Listed honestly | n/a |  |

## Approval gate

The subscription owner approves tier changes and top-ups. Bot use draws from a shared weekly usage pool that other Grok activity can consume, so check the pool before long routines.

## Evidence of completion

- The usage export report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the usage export report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final usage export report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- No free or Plus access to Grok Bot; Premium, Super, and Ultra prices are the 2026-12-25 snapshot and tax is excluded.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

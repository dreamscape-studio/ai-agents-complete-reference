# Date and currency format safety — Grok Bot

[Grok Bot reference](../README.md) | [localization index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Prevent Bot errors from date order, currency, and unit formats across locales.

## Inputs

- locales
- format rules

## Steps

1. Inventory every place language appears: interface, output, notifications, and support replies.
2. Test the format safety routine with real names, addresses, and holidays from the target locale.
3. Agree how untranslatable or ambiguous terms are flagged instead of guessed.
4. Schedule re-review when source text changes; stale translations mislead politely.
5. Publish the language list you actually support, with limits stated plainly.

## Locale record

| Locale | Variant | Reviewer | Date/number formats checked | Known gaps |
|---|---|---|---|---|
|  |  | Native reviewer named |  |  |
|  |  |  |  |  |

## Approval gate

The subscription owner approves tier changes and top-ups. Bot use draws from a shared weekly usage pool that other Grok activity can consume, so check the pool before long routines.

## Evidence of completion

- The format safety routine exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the format safety routine were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final format safety routine are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- No free or Plus access to Grok Bot; Premium, Super, and Ultra prices are the 2026-12-25 snapshot and tax is excluded.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

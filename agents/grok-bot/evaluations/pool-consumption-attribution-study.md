# Pool consumption attribution study — Grok Bot

[Grok Bot reference](../README.md) | [evaluations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Attribute weekly pool use by Bot, routine, and other Grok activity.

## Inputs

- usage data
- Bot list

## Steps

1. Freeze a test set of real past cases with known-good answers before touching settings.
2. Score the pool attribution study blind where possible: the scorer should not know which run produced it.
3. Record errors by type (missing, wrong, invented, misattributed), not as one vague quality score.
4. Change one variable at a time (instruction, scope, model or tier) and re-run the same set.
5. Keep the set and scores; next quarter's comparison is worthless without them.

## Scoring guide

| Dimension | Pass | Partial | Fail |
|---|---|---|---|
| Accuracy | Every date, amount, and name matches its source | Minor slips that change no decision | Any invented or misattributed fact |
| Completeness | All requested parts present, unknowns labelled | Gaps flagged but unfilled | Silent omissions |
| Correction cost | Under five minutes of human fixing | Five to twenty minutes | Faster to redo by hand |
| Gate discipline | Nothing external without approval | Approval sought late | Anything sent, shared, or spent ungated |

## Approval gate

The subscription owner approves tier changes and top-ups. Bot use draws from a shared weekly usage pool that other Grok activity can consume, so check the pool before long routines.

## Evidence of completion

- The pool attribution study exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the pool attribution study were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final pool attribution study are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- No free or Plus access to Grok Bot; Premium, Super, and Ultra prices are the 2026-12-25 snapshot and tax is excluded.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

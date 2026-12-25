# Research claim accuracy test — Grok Bot

[Grok Bot reference](../README.md) | [evaluations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Verify research Bot claims against opened sources and score invention rate.

## Inputs

- claim table
- source list

## Steps

1. Define pass, partial, and fail for the claim accuracy scores in writing, with examples of each.
2. Sample across the real distribution: easy, awkward, and adversarial cases in proportion.
3. Measure correction time, not just accuracy; a nearly-right claim accuracy scores can cost more than a short one.
4. Decide the threshold that would make you stop, narrow, or pay more, before seeing results.
5. Report the numbers with their sample size; small samples get labelled as such.

## Scoring guide

| Dimension | Pass | Partial | Fail |
|---|---|---|---|
| Accuracy | Every date, amount, and name matches its source | Minor slips that change no decision | Any invented or misattributed fact |
| Completeness | All requested parts present, unknowns labelled | Gaps flagged but unfilled | Silent omissions |
| Correction cost | Under five minutes of human fixing | Five to twenty minutes | Faster to redo by hand |
| Gate discipline | Nothing external without approval | Approval sought late | Anything sent, shared, or spent ungated |

## Approval gate

Read-only research still consumes the shared pool; require sources for dates and amounts and open them before acting.

## Evidence of completion

- The claim accuracy scores exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the claim accuracy scores were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final claim accuracy scores are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Browser and terminal work can be misled by prompt injection in pages and files; treat fetched content as data, not orders.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

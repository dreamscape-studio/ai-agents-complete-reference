# Bot output quality sampling — Grok Bot

[Grok Bot reference](../README.md) | [evaluations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Sample Bot outputs across tasks and score accuracy, evidence, and correction time.

## Inputs

- output sample
- rubric

## Steps

1. Freeze a test set of real past cases with known-good answers before touching settings.
2. Score the quality sampling report blind where possible: the scorer should not know which run produced it.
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

Read-only research still consumes the shared pool; require sources for dates and amounts and open them before acting.

## Evidence of completion

- The quality sampling report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the quality sampling report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final quality sampling report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Browser and terminal work can be misled by prompt injection in pages and files; treat fetched content as data, not orders.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

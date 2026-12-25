# Chat answer citation audit — Fyxer

[Fyxer reference](../README.md) | [evaluations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Ask twenty known-answer questions in chat and verify every citation opens the right thread or meeting.

## Inputs

- question set with answers
- citation checker

## Steps

1. Define pass, partial, and fail for the citation audit results in writing, with examples of each.
2. Sample across the real distribution: easy, awkward, and adversarial cases in proportion.
3. Measure correction time, not just accuracy; a nearly-right citation audit results can cost more than a short one.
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

Read-only ask: no approval needed to read the answer, but a human verifies it against the source thread or recording before acting on it.

## Evidence of completion

- The citation audit results exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the citation audit results were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final citation audit results are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Retrieval completeness across old mail and meetings is NOT VERIFIED; absence from an answer is not proof of absence.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

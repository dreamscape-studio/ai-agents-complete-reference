# Gmail draft quality sampling — Gemini Spark

[Gemini Spark reference](../README.md) | [evaluations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Sample twenty drafted replies for factual errors, tone, and unwanted commitments.

## Inputs

- draft sample
- source threads

## Steps

1. Define pass, partial, and fail for the draft quality report in writing, with examples of each.
2. Sample across the real distribution: easy, awkward, and adversarial cases in proportion.
3. Measure correction time, not just accuracy; a nearly-right draft quality report can cost more than a short one.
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

Approve the exact message, recipient, and attachments at the confirmation prompt before anything is sent. Never enter sign-in, payment, or sensitive details directly in the task thread; take over the browser for those fields.

## Evidence of completion

- The draft quality report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the draft quality report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final draft quality report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- The feature is experimental; Google warns mistakes and unintended actions are possible, and prompt injection from email, sites, or documents is a documented risk.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

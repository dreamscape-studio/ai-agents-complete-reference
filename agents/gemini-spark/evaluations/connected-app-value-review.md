# Connected app value review — Gemini Spark

[Gemini Spark reference](../README.md) | [evaluations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Score each connected app by tasks completed, errors, and data exposed, and disconnect the weakest.

## Inputs

- app list
- task history

## Steps

1. Pick the decision this evaluation informs: adopt, expand, renegotiate, or exit.
2. Build the connected app value review from cases the agent has not been tuned on, or the test proves nothing.
3. Have a second person score a subset independently and reconcile disagreements.
4. Separate product limits from instruction mistakes; they have different fixes.
5. File the rubric, cases, and scores together with the date and plan tier used.

## Scoring guide

| Dimension | Pass | Partial | Fail |
|---|---|---|---|
| Accuracy | Every date, amount, and name matches its source | Minor slips that change no decision | Any invented or misattributed fact |
| Completeness | All requested parts present, unknowns labelled | Gaps flagged but unfilled | Silent omissions |
| Correction cost | Under five minutes of human fixing | Five to twenty minutes | Faster to redo by hand |
| Gate discipline | Nothing external without approval | Approval sought late | Anything sent, shared, or spent ungated |

## Approval gate

Connect apps narrowly, one at a time, and review what each connected app or custom MCP server can read and write. Disconnect anything unused; audit monthly.

## Evidence of completion

- The connected app value review exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the connected app value review were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final connected app value review are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Custom MCP server behaviour depends on the server operator; Google-side sandboxing does not make a third-party server trustworthy.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

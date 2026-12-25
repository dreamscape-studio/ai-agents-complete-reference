# Team rollout readiness scoring — Fyxer

[Fyxer reference](../README.md) | [evaluations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Score each team on inbox sensitivity, consent readiness, and owner coverage before expanding seats.

## Inputs

- team list
- readiness criteria

## Steps

1. Freeze a test set of real past cases with known-good answers before touching settings.
2. Score the rollout readiness scores blind where possible: the scorer should not know which run produced it.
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

The account owner connects only their own Gmail or Outlook inbox and calendar. Shared or group mailboxes are unsupported; do not work around that by connecting a shared account as if it were personal.

## Evidence of completion

- The rollout readiness scores exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the rollout readiness scores were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final rollout readiness scores are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact OAuth scopes are NOT VERIFIED from public official pages; review them on the consent screen during procurement.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

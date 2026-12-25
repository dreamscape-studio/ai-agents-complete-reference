# Flow posts to wrong channel — Fyxer

[Fyxer reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

A Friday wrap Flow posts client numbers to an internal-wide channel; retract, notify, and lock destinations.

## Inputs

- Flow spec
- channel audiences

## Steps

1. Map the blast radius: who received, paid, or acted on the faulty Flow destination incident record.
2. Contain first (pause, revoke, correct), investigate second.
3. Look for siblings: the same loose instruction usually fails in more than one place.
4. Decide whether the fix is a narrower scope, a stronger gate, or retiring the task.
5. Add this case to your evaluation set so regressions are caught by test, not by users.

## Incident record

| Field | Entry |
|---|---|
| First noticed (date, by whom) |  |
| Trigger and scope |  |
| Who received or acted on faulty output |  |
| Containment taken |  |
| Root cause layer | Input / instruction / product limit / connection |
| Guardrail added |  |
| Added to evaluation set | Yes / no, with case reference |

## Approval gate

Nothing leaves the team until a named reviewer approves the exact text and audience. Chat answers and Flow output are retrieval, not truth; open the source thread first.

## Evidence of completion

- The Flow destination incident record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the Flow destination incident record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final Flow destination incident record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Chat answers can omit or misattribute context across Spaces; citations must be opened, not trusted from the summary.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

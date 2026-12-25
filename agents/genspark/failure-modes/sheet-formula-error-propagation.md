# Sheet formula error propagation — Genspark

[Genspark reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

A formula error propagates through a reporting sheet; trace precedents and add checks.

## Inputs

- sheet file
- formula list

## Steps

1. Map the blast radius: who received, paid, or acted on the faulty formula error record.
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

Approve exactly which email, meetings, and files feed SecondBrain and AI Drive. SOC 2 Type II and ISO 27001 are vendor claims in help material; certificates are NOT VERIFIED independently here.

## Evidence of completion

- The formula error record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the formula error record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final formula error record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Sub-processors, model providers receiving your data, and data residency are NOT VERIFIED here; ask before connecting regulated material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

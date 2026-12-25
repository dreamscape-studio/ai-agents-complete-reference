# Shared doc edit surprise — Gemini Spark

[Gemini Spark reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Task edits a shared document beyond the confirmed plan; revert, notify editors, and tighten confirmation.

## Inputs

- document history
- edit plan

## Steps

1. Map the blast radius: who received, paid, or acted on the faulty shared edit incident record.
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

Confirm the exact people and permission level before sharing. Editing shared Docs, Sheets, or Slides requires reviewing and confirming the planned edits first.

## Evidence of completion

- The shared edit incident record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the shared edit incident record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final shared edit incident record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Per-app third-party availability by region is NOT VERIFIED here; the November 2026 figure of more than 60 connected apps is a vendor claim.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

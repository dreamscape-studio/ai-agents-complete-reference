# Bulk task deletion surprise — Gemini Spark

[Gemini Spark reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

A bulk Google Tasks action deletes more than intended; restore from your list export and narrow future requests.

## Inputs

- task list export
- request wording

## Steps

1. Map the blast radius: who received, paid, or acted on the faulty bulk deletion recovery record.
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

Review the exact file, note, or task list before confirming deletion. Bulk actions on private Google Tasks can run without confirmation, so narrow the request first and check the result immediately.

## Evidence of completion

- The bulk deletion recovery record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the bulk deletion recovery record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final bulk deletion recovery record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Whether deleted remote-browser and code-execution data is recoverable is NOT VERIFIED; assume it is not.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

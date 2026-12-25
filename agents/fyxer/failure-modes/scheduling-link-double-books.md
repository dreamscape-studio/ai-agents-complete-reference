# Scheduling link double-books — Fyxer

[Fyxer reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

A booking link ignores a calendar block and double-books; fix buffers and re-confirm affected invitees.

## Inputs

- booking record
- calendar rules

## Steps

1. Describe the failure precisely: trigger, what the double-booking recovery note looked like, and who noticed first.
2. Reproduce it on a safe case before changing instructions or settings.
3. Separate cause layers: bad input, loose instruction, product limit, or stale connection.
4. Add the guardrail at the cheapest layer that actually prevents recurrence.
5. Write the detection signal so the next occurrence is caught by routine, not luck.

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

A human confirms the final times, time zones, and invitee list before any scheduling link or invitation goes out. Suggested times are drafts, not commitments.

## Evidence of completion

- The double-booking recovery note exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the double-booking recovery note were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final double-booking recovery note are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact plan gating for each scheduling sub-feature is NOT VERIFIED.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

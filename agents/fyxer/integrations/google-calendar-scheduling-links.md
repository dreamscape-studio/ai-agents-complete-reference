# Google Calendar scheduling links — Fyxer

[Fyxer reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Connect scheduling links to the right calendar with buffers, working hours, and time-zone display checked by a test booking.

## Inputs

- working hours
- buffer rules
- booking page text

## Steps

1. List exactly what data crosses this integration, in which direction, and how often.
2. Connect with the narrowest scope offered; prefer read-only until the tested scheduling link proves useful.
3. Run one supervised sync and reconcile the tested scheduling link against the source system record by record.
4. Write down the revocation path and test that disconnecting actually stops the flow.
5. Re-audit scope and membership monthly; integrations widen silently if nobody looks.

## Integration record

| Field | Entry |
|---|---|
| Systems connected |  |
| Data crossing, each direction |  |
| Scope granted | Read / write, exact objects |
| System of record |  |
| Owner and review date |  |
| Revocation path, tested |  |

## Approval gate

A human confirms the final times, time zones, and invitee list before any scheduling link or invitation goes out. Suggested times are drafts, not commitments.

## Evidence of completion

- The tested scheduling link exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the tested scheduling link were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final tested scheduling link are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact plan gating for each scheduling sub-feature is NOT VERIFIED.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

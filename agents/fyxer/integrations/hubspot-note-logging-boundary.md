# HubSpot note logging boundary — Fyxer

[Fyxer reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Decide what meeting outcomes and follow-ups are logged to HubSpot, by whom, and what stays only in the Space.

## Inputs

- HubSpot deal stages
- logging fields
- owner rules

## Steps

1. Write the data-minimisation rule before connecting: fields needed for the HubSpot logging boundary note, nothing else.
2. Connect in a test or low-sensitivity account first where the product allows it.
3. Verify the HubSpot logging boundary note end to end, including who can see it on the receiving side.
4. Set an owner and a review date in your integration register.
5. Plan the exit now: export format, deletion, and what breaks when it is switched off.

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

The Space or thread owner approves the exact recipient list before anything is shared. Viewers sign in free and read-only, but read access to client mail and meeting notes is still disclosure; remove anyone who no longer needs it.

## Evidence of completion

- The HubSpot logging boundary note exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the HubSpot logging boundary note were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final HubSpot logging boundary note are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact Viewer permissions per artefact type are NOT VERIFIED here; test with a non-sensitive Space before sharing client material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

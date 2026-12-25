# Slack channel asking etiquette — Fyxer

[Fyxer reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Set which Slack channels may ask Fyxer about which clients, so answers never land in a channel the client or wrong team can read.

## Inputs

- channel list with audiences
- client-channel mapping

## Steps

1. List exactly what data crosses this integration, in which direction, and how often.
2. Connect with the narrowest scope offered; prefer read-only until the channel asking rules proves useful.
3. Run one supervised sync and reconcile the channel asking rules against the source system record by record.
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

The Space or thread owner approves the exact recipient list before anything is shared. Viewers sign in free and read-only, but read access to client mail and meeting notes is still disclosure; remove anyone who no longer needs it.

## Evidence of completion

- The channel asking rules exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the channel asking rules were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final channel asking rules are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact Viewer permissions per artefact type are NOT VERIFIED here; test with a non-sensitive Space before sharing client material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

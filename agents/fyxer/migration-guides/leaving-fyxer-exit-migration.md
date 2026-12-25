# Leaving Fyxer exit migration — Fyxer

[Fyxer reference](../README.md) | [migration guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Exit cleanly: export Spaces and follow-ups, revoke Viewers, delete the account, and verify labels and folders revert.

## Inputs

- export list
- viewer register
- deletion date

## Steps

1. Decide what history is worth carrying; migrating everything is usually migrating noise.
2. Test the import path with the ugliest real records, not the cleanest.
3. Freeze changes during cutover or keep a change log to replay afterwards.
4. Reconcile totals, dates, and owners in the exit verification record before announcing the move.
5. Document what did not move and why, so nobody rediscovers it as a surprise.

## Mapping table

| Old home | New home | Transformation | Verified by |
|---|---|---|---|
| Records and history |  |  | Count reconciliation |
| People and permissions |  | Least-privilege re-grant | Access test |
| Instructions and automations |  | Rewritten, not copied blindly | Supervised run |
| Artefacts and attachments |  | Format checked openable | Sample opened |

## Approval gate

The mailbox owner approves deletion or label removal item by item for the first batch. Fyxer labels are reversible in Gmail or Outlook; deleted mail may not be, so export or archive first.

## Evidence of completion

- The exit verification record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the exit verification record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final exit verification record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Deletion timelines after account closure and label-revert behaviour must be verified in your own mailbox, not assumed from the FAQ.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

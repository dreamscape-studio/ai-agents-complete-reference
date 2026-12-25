# Spreadsheet reporting migration — Genspark

[Genspark reference](../README.md) | [migration guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Move reporting spreadsheets into AI Sheets with formula verification against the originals.

## Inputs

- sheet inventory
- formula list

## Steps

1. Decide what history is worth carrying; migrating everything is usually migrating noise.
2. Test the import path with the ugliest real records, not the cleanest.
3. Freeze changes during cutover or keep a change log to replay afterwards.
4. Reconcile totals, dates, and owners in the migrated reporting sheets before announcing the move.
5. Document what did not move and why, so nobody rediscovers it as a surprise.

## Mapping table

| Old home | New home | Transformation | Verified by |
|---|---|---|---|
| Records and history |  |  | Count reconciliation |
| People and permissions |  | Least-privilege re-grant | Access test |
| Instructions and automations |  | Rewritten, not copied blindly | Supervised run |
| Artefacts and attachments |  | Format checked openable | Sample opened |

## Approval gate

Approve exactly which email, meetings, and files feed SecondBrain and AI Drive. SOC 2 Type II and ISO 27001 are vendor claims in help material; certificates are NOT VERIFIED independently here.

## Evidence of completion

- The migrated reporting sheets exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the migrated reporting sheets were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final migrated reporting sheets are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Sub-processors, model providers receiving your data, and data residency are NOT VERIFIED here; ask before connecting regulated material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

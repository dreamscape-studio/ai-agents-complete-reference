# Personal to family sharing migration — Gemini Spark

[Gemini Spark reference](../README.md) | [migration guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Move personal lists and calendars into family-shared versions without exposing private items.

## Inputs

- list inventory
- family members

## Steps

1. Decide what history is worth carrying; migrating everything is usually migrating noise.
2. Test the import path with the ugliest real records, not the cleanest.
3. Freeze changes during cutover or keep a change log to replay afterwards.
4. Reconcile totals, dates, and owners in the family sharing migration record before announcing the move.
5. Document what did not move and why, so nobody rediscovers it as a surprise.

## Mapping table

| Old home | New home | Transformation | Verified by |
|---|---|---|---|
| Records and history |  |  | Count reconciliation |
| People and permissions |  | Least-privilege re-grant | Access test |
| Instructions and automations |  | Rewritten, not copied blindly | Supervised run |
| Artefacts and attachments |  | Format checked openable | Sample opened |

## Approval gate

Confirm the exact people and permission level before sharing. Editing shared Docs, Sheets, or Slides requires reviewing and confirming the planned edits first.

## Evidence of completion

- The family sharing migration record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the family sharing migration record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final family sharing migration record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Per-app third-party availability by region is NOT VERIFIED here; the November 2026 figure of more than 60 connected apps is a vendor claim.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

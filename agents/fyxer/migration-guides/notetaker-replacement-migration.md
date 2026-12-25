# Notetaker replacement migration — Fyxer

[Fyxer reference](../README.md) | [migration guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Move meeting notes from a previous notetaker: consent wording, recording archive, and summary format alignment.

## Inputs

- old notetaker archive
- consent text
- format needs

## Steps

1. Write the mapping table before moving anything: old field, new field, transformation, owner.
2. Check identity and permissions on both sides; migrations leak through stale access.
3. Move in batches with counts at each step so losses are arithmetic, not vibes.
4. Verify the notetaker migration record with the people who will actually use it, not only the person who moved it.
5. Close the old home deliberately: revoke access, then delete or archive per policy.

## Mapping table

| Old home | New home | Transformation | Verified by |
|---|---|---|---|
| Records and history |  |  | Count reconciliation |
| People and permissions |  | Least-privilege re-grant | Access test |
| Instructions and automations |  | Rewritten, not copied blindly | Supervised run |
| Artefacts and attachments |  | Format checked openable | Sample opened |

## Approval gate

The meeting host confirms participant notification and consent wording before the notetaker joins, and honours any decline or removal request immediately. Recording-consent law varies by place and sector and remains your obligation.

## Evidence of completion

- The notetaker migration record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the notetaker migration record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final notetaker migration record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact retention for recordings and transcripts is NOT VERIFIED; some marketing pages describe email-content storage differently from the help centre, which states 12-month copies.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

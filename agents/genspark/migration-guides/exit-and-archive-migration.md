# Exit and archive migration — Genspark

[Genspark reference](../README.md) | [migration guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Exit Genspark: export deliverables, AI Drive, and SecondBrain notes, then close connectors.

## Inputs

- export inventory
- connector list

## Steps

1. Write the mapping table before moving anything: old field, new field, transformation, owner.
2. Check identity and permissions on both sides; migrations leak through stale access.
3. Move in batches with counts at each step so losses are arithmetic, not vibes.
4. Verify the exit archive pack with the people who will actually use it, not only the person who moved it.
5. Close the old home deliberately: revoke access, then delete or archive per policy.

## Mapping table

| Old home | New home | Transformation | Verified by |
|---|---|---|---|
| Records and history |  |  | Count reconciliation |
| People and permissions |  | Least-privilege re-grant | Access test |
| Instructions and automations |  | Rewritten, not copied blindly | Supervised run |
| Artefacts and attachments |  | Format checked openable | Sample opened |

## Approval gate

Export anything worth keeping from AI Drive and SecondBrain before deleting. Credits do not roll over on downgrade and the free daily refill stops after the lifetime allowance.

## Evidence of completion

- The exit archive pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the exit archive pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final exit archive pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Retention and deletion timelines for AI Drive, SecondBrain memory, and cloud-computer files are NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

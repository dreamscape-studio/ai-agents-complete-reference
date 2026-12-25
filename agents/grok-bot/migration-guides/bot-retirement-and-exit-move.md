# Bot retirement and exit move — Grok Bot

[Grok Bot reference](../README.md) | [migration guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Retire Bots and exit: export files, revoke connectors, cancel tier, verify deletion.

## Inputs

- Bot list
- export inventory

## Steps

1. Write the mapping table before moving anything: old field, new field, transformation, owner.
2. Check identity and permissions on both sides; migrations leak through stale access.
3. Move in batches with counts at each step so losses are arithmetic, not vibes.
4. Verify the retirement exit record with the people who will actually use it, not only the person who moved it.
5. Close the old home deliberately: revoke access, then delete or archive per policy.

## Mapping table

| Old home | New home | Transformation | Verified by |
|---|---|---|---|
| Records and history |  |  | Count reconciliation |
| People and permissions |  | Least-privilege re-grant | Access test |
| Instructions and automations |  | Rewritten, not copied blindly | Supervised run |
| Artefacts and attachments |  | Format checked openable | Sample opened |

## Approval gate

Export or back up files from the cloud computer before deletion, and confirm the exact paths. A Bot with terminal access can remove more than the file you named if the instruction is loose.

## Evidence of completion

- The retirement exit record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the retirement exit record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final retirement exit record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Recovery of deleted cloud-computer files and retention after cancellation are NOT VERIFIED here; keep your own backups.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

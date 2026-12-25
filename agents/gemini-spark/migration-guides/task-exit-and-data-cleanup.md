# Task exit and data cleanup — Gemini Spark

[Gemini Spark reference](../README.md) | [migration guides index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Exit Task cleanly: export artefacts, disconnect apps, delete remote browser and code data, pause schedules.

## Inputs

- task inventory
- app list

## Steps

1. Write the mapping table before moving anything: old field, new field, transformation, owner.
2. Check identity and permissions on both sides; migrations leak through stale access.
3. Move in batches with counts at each step so losses are arithmetic, not vibes.
4. Verify the exit cleanup record with the people who will actually use it, not only the person who moved it.
5. Close the old home deliberately: revoke access, then delete or archive per policy.

## Mapping table

| Old home | New home | Transformation | Verified by |
|---|---|---|---|
| Records and history |  |  | Count reconciliation |
| People and permissions |  | Least-privilege re-grant | Access test |
| Instructions and automations |  | Rewritten, not copied blindly | Supervised run |
| Artefacts and attachments |  | Format checked openable | Sample opened |

## Approval gate

Review the exact file, note, or task list before confirming deletion. Bulk actions on private Google Tasks can run without confirmation, so narrow the request first and check the result immediately.

## Evidence of completion

- The exit cleanup record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the exit cleanup record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final exit cleanup record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Whether deleted remote-browser and code-execution data is recoverable is NOT VERIFIED; assume it is not.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

# Account eligibility boundary audit — Gemini Spark

[Gemini Spark reference](../README.md) | [security audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Verify personal account eligibility, History setting, age, and region exclusions for every user in the household.

## Inputs

- account list
- region rules

## Steps

1. Scope the audit: accounts, connections, shared artefacts, and the eligibility audit record it must produce.
2. List every grant (who, what scope, since when, approved by whom) before judging any of them.
3. Test revocation on one low-risk grant and confirm access actually ends.
4. Rank findings by blast radius, not by how easy they are to fix.
5. Close with owners and dates per finding; an audit without owners is a diary entry.

## Findings register

| Finding | Blast radius | Owner | Fix by | Verified fixed |
|---|---|---|---|---|
|  |  |  |  | Re-test, not screenshot |
|  |  |  |  |  |
|  |  |  |  |  |

## Approval gate

Connect apps narrowly, one at a time, and review what each connected app or custom MCP server can read and write. Disconnect anything unused; audit monthly.

## Evidence of completion

- The eligibility audit record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the eligibility audit record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final eligibility audit record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Custom MCP server behaviour depends on the server operator; Google-side sandboxing does not make a third-party server trustworthy.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

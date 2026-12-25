# Payment cap and Wallet audit — Gemini Spark

[Gemini Spark reference](../README.md) | [security audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Verify Google Pay spending caps, Wallet receipts, and which tasks may check out.

## Inputs

- cap settings
- receipt history

## Steps

1. Scope the audit: accounts, connections, shared artefacts, and the payment audit record it must produce.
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

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The payment audit record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the payment audit record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final payment audit record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

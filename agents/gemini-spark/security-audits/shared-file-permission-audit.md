# Shared file permission audit — Gemini Spark

[Gemini Spark reference](../README.md) | [security audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Audit shared Docs, Sheets, and Slides Task can edit, and who else can see the edits.

## Inputs

- shared file list
- editors

## Steps

1. Start from the threat you actually face: curious insider, compromised account, or vendor breach.
2. Trace one sensitive record end to end and note every place the shared file audit report exposes it.
3. Check the boring controls first: MFA, stale members, shared logins, allow-always grants.
4. Verify vendor claims against documents, and mark unverified claims as such.
5. Re-run the same checks after fixes; do not accept screenshots as proof.

## Findings register

| Finding | Blast radius | Owner | Fix by | Verified fixed |
|---|---|---|---|---|
|  |  |  |  | Re-test, not screenshot |
|  |  |  |  |  |
|  |  |  |  |  |

## Approval gate

Confirm the exact people and permission level before sharing. Editing shared Docs, Sheets, or Slides requires reviewing and confirming the planned edits first.

## Evidence of completion

- The shared file audit report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the shared file audit report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final shared file audit report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Per-app third-party availability by region is NOT VERIFIED here; the November 2026 figure of more than 60 connected apps is a vendor claim.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

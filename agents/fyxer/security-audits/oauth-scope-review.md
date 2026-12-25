# OAuth scope review — Fyxer

[Fyxer reference](../README.md) | [security audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Review the exact Gmail or Outlook scopes granted at connection and record them against your data policy.

## Inputs

- consent screens
- data policy

## Steps

1. Start from the threat you actually face: curious insider, compromised account, or vendor breach.
2. Trace one sensitive record end to end and note every place the OAuth scope review record exposes it.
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

The account owner connects only their own Gmail or Outlook inbox and calendar. Shared or group mailboxes are unsupported; do not work around that by connecting a shared account as if it were personal.

## Evidence of completion

- The OAuth scope review record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the OAuth scope review record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final OAuth scope review record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact OAuth scopes are NOT VERIFIED from public official pages; review them on the consent screen during procurement.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

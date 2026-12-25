# Personal versus team boundary audit — Grok Bot

[Grok Bot reference](../README.md) | [security audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Audit leakage between personal and Team Bots through shared files and sign-ins.

## Inputs

- Bot list
- file inventory

## Steps

1. Start from the threat you actually face: curious insider, compromised account, or vendor breach.
2. Trace one sensitive record end to end and note every place the boundary audit report exposes it.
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

The account or Team Bot owner approves membership and audience before sharing. Anything on the shared cloud computer is reachable by every personal Bot on the account.

## Evidence of completion

- The boundary audit report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the boundary audit report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final boundary audit report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Team Bot permission granularity and enterprise admin controls beyond the official docs are NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

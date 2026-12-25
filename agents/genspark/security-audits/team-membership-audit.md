# Team membership audit — Genspark

[Genspark reference](../README.md) | [security audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Audit GenTeam membership and deliverable ownership after staff changes.

## Inputs

- team list
- project list

## Steps

1. Start from the threat you actually face: curious insider, compromised account, or vendor breach.
2. Trace one sensitive record end to end and note every place the membership audit report exposes it.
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

The workspace owner approves who receives the deliverable and whether they get an editable file, a view link, or an export. Check GenTeam membership before sharing client work.

## Evidence of completion

- The membership audit report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the membership audit report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final membership audit report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- GenTeam permission granularity per artefact is NOT VERIFIED here; test with a non-sensitive deliverable first.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

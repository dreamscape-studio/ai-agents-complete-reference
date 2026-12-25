# Custom agent permission audit — Genspark

[Genspark reference](../README.md) | [security audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Audit custom agents' tools, data access, and approval points against their specs.

## Inputs

- agent list
- specs

## Steps

1. Scope the audit: accounts, connections, shared artefacts, and the custom agent audit report it must produce.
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

Review each connector's scope before authorising it, starting read-only where possible. A connector that can write email, calendar, or files needs a named owner and a revocation path.

## Evidence of completion

- The custom agent audit report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the custom agent audit report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final custom agent audit report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Connector catalogue depth varies by service; a listed connector is not proof of write access or reliability.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

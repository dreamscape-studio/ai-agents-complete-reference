# Access revocation drill audit — Grok Bot

[Grok Bot reference](../README.md) | [security audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Revoke a connector and a Team Bot member and verify access actually ends.

## Inputs

- test connector
- test member

## Steps

1. Freeze changes during the audit or log them, or the revocation drill record describes a moving target.
2. Sample real artefacts (shares, approvals, exports) rather than trusting settings pages.
3. Separate configuration risk from product limits; they need different responses.
4. Write findings so a non-specialist owner can act on them without translation.
5. Set the next audit date now, while the findings are still uncomfortable.

## Findings register

| Finding | Blast radius | Owner | Fix by | Verified fixed |
|---|---|---|---|---|
|  |  |  |  | Re-test, not screenshot |
|  |  |  |  |  |
|  |  |  |  |  |

## Approval gate

Review each connector or MCP server's scope before authorising, and record who approved it. Shared sign-ins mean one Bot's login is every Bot's login.

## Evidence of completion

- The revocation drill record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the revocation drill record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final revocation drill record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- MCP server trustworthiness depends on the operator; model selection per Bot task is NOT VERIFIED.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

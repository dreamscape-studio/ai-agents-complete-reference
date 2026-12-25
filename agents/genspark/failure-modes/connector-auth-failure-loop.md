# Connector auth failure loop — Genspark

[Genspark reference](../README.md) | [failure modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

A connector repeatedly fails authentication; revoke, reconnect narrowly, and check scope.

## Inputs

- connector details
- error log

## Steps

1. Assume it will happen again and design the recovery path for the auth failure diagnosis first.
2. Check what the agent believed at the time: sources, scope, and approvals it used.
3. Fix the instruction or scope, then re-run the failing case plus two neighbours.
4. Tell affected people what was wrong and what changed; silent fixes erode trust.
5. Log it with date, impact, and fix so patterns across failures become visible.

## Incident record

| Field | Entry |
|---|---|
| First noticed (date, by whom) |  |
| Trigger and scope |  |
| Who received or acted on faulty output |  |
| Containment taken |  |
| Root cause layer | Input / instruction / product limit / connection |
| Guardrail added |  |
| Added to evaluation set | Yes / no, with case reference |

## Approval gate

Review each connector's scope before authorising it, starting read-only where possible. A connector that can write email, calendar, or files needs a named owner and a revocation path.

## Evidence of completion

- The auth failure diagnosis exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the auth failure diagnosis were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final auth failure diagnosis are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Connector catalogue depth varies by service; a listed connector is not proof of write access or reliability.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

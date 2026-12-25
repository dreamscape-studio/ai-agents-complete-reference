# Email and calendar connector scope — Genspark

[Genspark reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Scope email and calendar connectors to the mailboxes and calendars Super Agent may read or write.

## Inputs

- account list
- scope options

## Steps

1. List exactly what data crosses this integration, in which direction, and how often.
2. Connect with the narrowest scope offered; prefer read-only until the connector scope record proves useful.
3. Run one supervised sync and reconcile the connector scope record against the source system record by record.
4. Write down the revocation path and test that disconnecting actually stops the flow.
5. Re-audit scope and membership monthly; integrations widen silently if nobody looks.

## Integration record

| Field | Entry |
|---|---|
| Systems connected |  |
| Data crossing, each direction |  |
| Scope granted | Read / write, exact objects |
| System of record |  |
| Owner and review date |  |
| Revocation path, tested |  |

## Approval gate

Review each connector's scope before authorising it, starting read-only where possible. A connector that can write email, calendar, or files needs a named owner and a revocation path.

## Evidence of completion

- The connector scope record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the connector scope record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final connector scope record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Connector catalogue depth varies by service; a listed connector is not proof of write access or reliability.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

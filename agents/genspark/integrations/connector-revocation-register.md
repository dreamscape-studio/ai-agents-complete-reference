# Connector revocation register — Genspark

[Genspark reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Maintain a register of connectors with owner, scope, and tested revocation steps.

## Inputs

- connector list
- owners

## Steps

1. Write the data-minimisation rule before connecting: fields needed for the revocation register file, nothing else.
2. Connect in a test or low-sensitivity account first where the product allows it.
3. Verify the revocation register file end to end, including who can see it on the receiving side.
4. Set an owner and a review date in your integration register.
5. Plan the exit now: export format, deletion, and what breaks when it is switched off.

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

- The revocation register file exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the revocation register file were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final revocation register file are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Connector catalogue depth varies by service; a listed connector is not proof of write access or reliability.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

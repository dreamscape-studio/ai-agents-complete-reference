# Phone and text setup verification — Genspark

[Genspark reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Verify phone setup, caller identity, and credit cost before Super Agent calls or texts anyone.

## Inputs

- phone setup status
- call purposes

## Steps

1. Decide the system of record first: when the two sides disagree, which one wins for the phone setup verification record?
2. Authorise the connection as the named owner, not a shared or borrowed account.
3. Seed it with a small, checkable subset before opening the full history.
4. Watch the first week for duplicates, missing fields, and timezone drift in the phone setup verification record.
5. Document the failure behaviour: what queues, what retries, and what a human must redo.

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

A named human approves the exact message, call script, or text and its recipient list before Super Agent sends or dials. Phone calls and texts need membership, phone setup, and credits; confirm all three first.

## Evidence of completion

- The phone setup verification record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the phone setup verification record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final phone setup verification record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Call and text availability, caller identification, and per-call credit cost by country are NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

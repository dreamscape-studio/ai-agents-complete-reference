# Teams meeting and chat scope — Fyxer

[Fyxer reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Configure Teams notetaker joins and chat asking separately, since meeting consent and chat audience are different risks.

## Inputs

- Teams meeting types
- chat audiences
- consent wording

## Steps

1. Decide the system of record first: when the two sides disagree, which one wins for the Teams scope configuration record?
2. Authorise the connection as the named owner, not a shared or borrowed account.
3. Seed it with a small, checkable subset before opening the full history.
4. Watch the first week for duplicates, missing fields, and timezone drift in the Teams scope configuration record.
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

The meeting host confirms participant notification and consent wording before the notetaker joins, and honours any decline or removal request immediately. Recording-consent law varies by place and sector and remains your obligation.

## Evidence of completion

- The Teams scope configuration record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the Teams scope configuration record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final Teams scope configuration record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Exact retention for recordings and transcripts is NOT VERIFIED; some marketing pages describe email-content storage differently from the help centre, which states 12-month copies.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

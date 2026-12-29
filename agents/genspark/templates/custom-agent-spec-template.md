# Custom agent spec template — Genspark

[Genspark reference](../README.md) | [templates index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Template for custom agents: purpose, tools, data, gates, tests, owner.

## Inputs

- agent purpose
- tool list

## Steps

1. Start from the decision this agent spec shell supports and delete fields that do not serve it.
2. Name one owner and one reviewer; shared ownership means no ownership.
3. Record unknowns explicitly instead of leaving them blank.
4. Store the finished agent spec shell with its inputs so it can be audited later.
5. Retire fields nobody fills in honestly; they only create false confidence.

## Fill-in fields

| Field | Value |
|---|---|
| Owner |  |
| Reviewer |  |
| Date and time zone |  |
| Scope (whose data, what window) |  |
| Artefact produced |  |
| Approval gate satisfied by |  |
| Evidence filed at |  |
| Unknowns and NOT VERIFIED items |  |

## Approval gate

Review each connector's scope before authorising it, starting read-only where possible. A connector that can write email, calendar, or files needs a named owner and a revocation path.

## Evidence of completion

- The agent spec shell exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the agent spec shell were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final agent spec shell are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Connector catalogue depth varies by service; a listed connector is not proof of write access or reliability.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

## Fill-in template

| Field | Your entry |
|---|---|
| Task | custom agent spec template |
| Goal in one sentence |  |
| Deadline |  |
| Budget / time ceiling |  |
| Inputs provided |  |
| Must never happen without my yes |  |
| Evidence of done |  |
| Review date and owner |  |

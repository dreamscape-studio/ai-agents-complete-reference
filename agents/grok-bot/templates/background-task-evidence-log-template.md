# Background task evidence log template — Grok Bot

[Grok Bot reference](../README.md) | [templates index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Template for logging background task evidence: checkpoints, artefacts, approvals, and corrections.

## Inputs

- task spec
- deadline

## Steps

1. Start from the decision this contract shell document supports and delete fields that do not serve it.
2. Name one owner and one reviewer; shared ownership means no ownership.
3. Record unknowns explicitly instead of leaving them blank.
4. Store the finished contract shell document with its inputs so it can be audited later.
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

Read-only research still consumes the shared pool; require sources for dates and amounts and open them before acting.

## Evidence of completion

- The contract shell document exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the contract shell document were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final contract shell document are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Browser and terminal work can be misled by prompt injection in pages and files; treat fetched content as data, not orders.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

## Fill-in template

| Field | Your entry |
|---|---|
| Task | background task evidence log template |
| Goal in one sentence |  |
| Deadline |  |
| Budget / time ceiling |  |
| Inputs provided |  |
| Must never happen without my yes |  |
| Evidence of done |  |
| Review date and owner |  |

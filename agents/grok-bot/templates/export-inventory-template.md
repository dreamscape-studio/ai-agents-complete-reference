# Export inventory template — Grok Bot

[Grok Bot reference](../README.md) | [templates index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Template for export inventories: item, format, completeness, storage, owner.

## Inputs

- export list
- formats

## Steps

1. Start from the decision this inventory shell sheet supports and delete fields that do not serve it.
2. Name one owner and one reviewer; shared ownership means no ownership.
3. Record unknowns explicitly instead of leaving them blank.
4. Store the finished inventory shell sheet with its inputs so it can be audited later.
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

Approve exactly which files, mailboxes, and accounts a Bot may touch. Some sign-in steps still need the human: passkeys, some CAPTCHAs, QR or device approvals, and bank verification.

## Evidence of completion

- The inventory shell sheet exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the inventory shell sheet were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final inventory shell sheet are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Data residency, sub-processors, and training use are NOT VERIFIED here; check current official docs before connecting regulated material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

## Fill-in template

| Field | Your entry |
|---|---|
| Task | export inventory template |
| Goal in one sentence |  |
| Deadline |  |
| Budget / time ceiling |  |
| Inputs provided |  |
| Must never happen without my yes |  |
| Evidence of done |  |
| Review date and owner |  |

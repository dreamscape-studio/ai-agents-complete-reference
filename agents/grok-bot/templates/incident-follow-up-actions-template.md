# Incident follow-up actions template — Grok Bot

[Grok Bot reference](../README.md) | [templates index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Template for incident follow-up actions: guardrails, owners, dates, and verification tests.

## Inputs

- incident details
- timeline

## Steps

1. Copy the template; never edit the master in place for one case.
2. Write dates with time zones and amounts with currencies, every time.
3. Keep the evidence and gate sections even when the case feels routine.
4. Review the completed incident shell document against its sources before relying on it.
5. Version the template when policy, pricing, or product behaviour changes.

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

- The incident shell document exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the incident shell document were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final incident shell document are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Data residency, sub-processors, and training use are NOT VERIFIED here; check current official docs before connecting regulated material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

## Fill-in template

| Field | Your entry |
|---|---|
| Task | incident follow up actions template |
| Goal in one sentence |  |
| Deadline |  |
| Budget / time ceiling |  |
| Inputs provided |  |
| Must never happen without my yes |  |
| Evidence of done |  |
| Review date and owner |  |

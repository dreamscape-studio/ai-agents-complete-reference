# Incident first hour checklist — Grok Bot

[Grok Bot reference](../README.md) | [checklists index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

First-hour incident checks: contain, assess blast radius, notify, log.

## Inputs

- incident details
- contact list

## Steps

- [ ] Do the read-only checks first and the state-changing ones last.
- [ ] Where an item says confirm, open the actual screen or document and look.
- [ ] Escalate rather than improvise when an item cannot be completed.
- [ ] Keep the signed list with the incident checklist so the check is auditable later.
- [ ] Date the checklist version; product changes quietly invalidate old lists.

## Approval gate

Approve exactly which files, mailboxes, and accounts a Bot may touch. Some sign-in steps still need the human: passkeys, some CAPTCHAs, QR or device approvals, and bank verification.

## Evidence of completion

- The incident checklist exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the incident checklist were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final incident checklist are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Data residency, sub-processors, and training use are NOT VERIFIED here; check current official docs before connecting regulated material.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

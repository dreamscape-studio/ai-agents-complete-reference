# Before external send checklist — Grok Bot

[Grok Bot reference](../README.md) | [checklists index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Checks before external sends: recipient, content, attachments, approval record.

## Inputs

- message draft
- recipient list

## Steps

- [ ] Assign one owner for the whole list; split lists drop items between people.
- [ ] Verify against sources (settings pages, source threads, receipts), not memory.
- [ ] Record dates and names beside items that assert a fact about the world.
- [ ] Treat an unchecked box as a decision to accept that risk, made explicitly.
- [ ] Review the list after each use and delete items that no longer bite.

## Approval gate

Approve the exact message and recipient at the approval prompt. Prefer allow-once over allow-always for anything external; review every allow-always grant on a schedule.

## Evidence of completion

- The external send checklist exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the external send checklist were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final external send checklist are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Approval and Auto-review behaviour per action type is documented in general terms; exact coverage of every connector action is NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

# Inbox triage Bot workflow — Grok Bot

[Grok Bot reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

A Bot triages Gmail into decisions, drafts, and FYI with send authority kept human.

## Inputs

- mailbox scope
- triage rules

## Steps

1. Name the owner, the inputs, and who receives the triage digest and drafts; ambiguous ownership is where this workflow will break.
2. Draft the instruction for the named Bot with explicit scope, date window, and what to exclude.
3. Compare the first triage digest and drafts with what a careful human would have produced from the same inputs.
4. Record every correction as an instruction change so the next run inherits it.
5. Set a review date and a kill switch: who can pause it, and how, without asking the agent.

## Approval gate

Approve the exact message and recipient at the approval prompt. Prefer allow-once over allow-always for anything external; review every allow-always grant on a schedule.

## Evidence of completion

- The triage digest and drafts exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the triage digest and drafts were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final triage digest and drafts are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Approval and Auto-review behaviour per action type is documented in general terms; exact coverage of every connector action is NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

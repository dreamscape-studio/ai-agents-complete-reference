# Coding delegation workflow — Grok Bot

[Grok Bot reference](../README.md) | [workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Delegate a coding task to a subagent with scope, tests, and review gate defined.

## Inputs

- task spec
- repository
- test command

## Steps

1. Name the owner, the inputs, and who receives the reviewed code change; ambiguous ownership is where this workflow will break.
2. Draft the instruction for the named Bot with explicit scope, date window, and what to exclude.
3. Compare the first reviewed code change with what a careful human would have produced from the same inputs.
4. Record every correction as an instruction change so the next run inherits it.
5. Set a review date and a kill switch: who can pause it, and how, without asking the agent.

## Approval gate

A named reviewer approves the exact post, page, or document and its audience. Auto-review is a safety net, not an editor.

## Evidence of completion

- The reviewed code change exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the reviewed code change were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final reviewed code change are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Country availability list is NOT VERIFIED here; generated content can be wrong in ways that read confidently.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

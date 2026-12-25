# Google Tasks Hygiene Workflows: Budget-capped Run

[Doti overview](../README.md) | [Workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for budget-capped run work centred on google tasks hygiene. Documented basis: Tasks access can create, update, complete and delete tasks. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Lists in scope
- What counts as completable by the agent
- Deletion rules
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Stages
| Stage | Owner | Output |
|---|---|---|
| Intake | You | One-sentence goal plus constraints |
| Preparation | Doti | Draft, options or gathered sources |
| Review gate | You | Explicit yes, edit, or stop |
| Execution | Doti | Completed action or delivered artefact |
| Closure | You | Evidence checked and filed |

## Core sequence
1. Ask for a cleanup proposal, not cleanup itself
2. Approve completions and deletions item by item
3. Review the list weekly for agent-created noise

## Handoffs and interruption
State lives in the task or thread, not in your memory: if you switch device or pause overnight, the next surface must show the same stage, ceiling and open question. If a stage stalls, ask for status only - never re-issue the whole instruction, which risks a duplicate external action.

## Approval gate
Deleting or completing tasks waits for your itemised yes. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Proposal with your approve/reject marks per item. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Tasks deleted that were reminders you still needed.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.

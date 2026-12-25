# Plugins Workflows: Escalation Path

[Comma overview](../README.md) | [Workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for escalation path work centred on plugins. Documented basis: plugins extend Comma; each is third-party surface area. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Plugin publisher, permissions requested and data it can see
- The single job it must do better than the built-in path
- Removal plan if it misbehaves
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Stages
| Stage | Owner | Output |
|---|---|---|
| Intake | You | One-sentence goal plus constraints |
| Preparation | Comma | Draft, options or gathered sources |
| Review gate | You | Explicit yes, edit, or stop |
| Execution | Comma | Completed action or delivered artefact |
| Closure | You | Evidence checked and filed |

## Core sequence
1. Install in a test workspace or with the narrowest account first
2. Run one real task and inspect what it accessed
3. Remove it once to prove removal works, then reinstall if kept

## Handoffs and interruption
State lives in the task or thread, not in your memory: if you switch device or pause overnight, the next surface must show the same stage, ceiling and open question. If a stage stalls, ask for status only - never re-issue the whole instruction, which risks a duplicate external action.

## Approval gate
Installing or widening a plugin scope requires your yes with permissions listed. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Permission screenshot or record plus one verified task output. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A plugin quietly holding broad account access after its trial ended.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

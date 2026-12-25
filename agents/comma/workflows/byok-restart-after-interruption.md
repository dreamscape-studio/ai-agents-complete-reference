# Bring Your Own Key Workflows: Restart after Interruption

[Comma overview](../README.md) | [Workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for restart after interruption work centred on bring your own key. Documented basis: your own API key, ChatGPT or Claude plan can power advanced models. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Provider, key scope and where the key is stored
- Monthly spend cap at the provider, not only in Comma
- Which tasks may use the key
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
1. Set a hard cap in the provider console before first use
2. Run one task and reconcile provider usage against the report
3. Rotate the key once to prove rotation is painless

## Handoffs and interruption
State lives in the task or thread, not in your memory: if you switch device or pause overnight, the next surface must show the same stage, ceiling and open question. If a stage stalls, ask for status only - never re-issue the whole instruction, which risks a duplicate external action.

## Approval gate
Key creation, rotation and cap changes are yours alone; never paste keys into chat. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Provider usage page matching the task report within rounding. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: An uncapped key turning a runaway Loop into a real bill.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

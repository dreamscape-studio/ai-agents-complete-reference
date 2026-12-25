# Schedule-Change Push Alerts Workflows: Multi-person Review

[Fambot overview](../README.md) | [Workflows index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for multi-person review work centred on schedule-change push alerts. Documented basis: schedule-change detection sends a push notification. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Change types worth a push versus digest-only
- Quiet hours for pushes
- Who must acknowledge a change
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Stages
| Stage | Owner | Output |
|---|---|---|
| Intake | You | One-sentence goal plus constraints |
| Preparation | Fambot | Draft, options or gathered sources |
| Review gate | You | Explicit yes, edit, or stop |
| Execution | Fambot | Completed action or delivered artefact |
| Closure | You | Evidence checked and filed |

## Core sequence
1. Review every push for a month: acted, noise or missed
2. Tighten thresholds until pushes mean action
3. Confirm acknowledgement habit between parents

## Handoffs and interruption
State lives in the task or thread, not in your memory: if you switch device or pause overnight, the next surface must show the same stage, ceiling and open question. If a stage stalls, ask for status only - never re-issue the whole instruction, which risks a duplicate external action.

## Approval gate
Calendar sync or updates from changes wait for your permission. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Push log with acknowledgement times. Check it against the source system, not against Fambot's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Push fatigue causing a real change to be swiped away.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.

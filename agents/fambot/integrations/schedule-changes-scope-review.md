# Schedule-Change Push Alerts Integrations: Scope Review

[Fambot overview](../README.md) | [Integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for scope review work centred on schedule-change push alerts. Documented basis: schedule-change detection sends a push notification. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Change types worth a push versus digest-only
- Quiet hours for pushes
- Who must acknowledge a change
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Connect in this order
1. Review every push for a month: acted, noise or missed
2. Tighten thresholds until pushes mean action
3. Confirm acknowledgement habit between parents

## Scope discipline
Grant the narrowest scope that completes one real task, run that task, then decide whether wider access earned its place. Record what you connected, when, and with what scope in your own register outside Fambot.

## Verify and disconnect
Prove the connection works with a read-only question whose answer you already know. Then rehearse disconnecting: revoke in Fambot and, where the provider allows, in the provider's own security page, and confirm the next request fails cleanly.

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

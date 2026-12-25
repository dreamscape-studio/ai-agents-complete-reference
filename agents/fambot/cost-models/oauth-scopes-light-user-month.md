# OAuth Scope Review Cost Models: Light-user Month

[Fambot overview](../README.md) | [Cost Models index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for light-user month work centred on oauth scope review. Documented basis: connection uses OAuth; scopes define real access. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Scopes requested per service
- Read versus write scope differences
- Revocation path in Google account settings
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Documented price basis
Free while in beta with no card; a free tier and a paid tier are planned, paid price unpublished. Prices are a dated snapshot (2026-12-25); confirm at checkout.

## Model
Total monthly cost = plan price + usage charges + purchases made for you + your review time valued honestly. Fill three scenarios (light, expected, spike) using your own last month of real tasks, not marketing examples.

## Build sequence
1. Screenshot or record scopes at consent time
2. Revoke in Google settings once as a drill
3. Reconnect with the same narrow scope

## Ceiling rule
Set one ceiling covering plan, usage and agent-made purchases. If two consecutive months break it, downgrade scope before upgrading plan.

## Approval gate
Approving consent screens is done slowly, scope by scope. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Scope record plus revocation drill result. Check it against the source system, not against Fambot's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Write scopes granted for a read-only job.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.

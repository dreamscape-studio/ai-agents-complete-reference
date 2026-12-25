# Appointment Watching Playbook: Clean Exit

[Doti overview](../README.md) | [Playbooks index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for clean exit work centred on appointment watching. Documented basis: website watching can check for earlier appointment slots each morning. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Site, service and acceptable date window
- Check cadence and alert threshold
- Booking authority if a slot opens
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Phases
1. Prepare: Define the window and alert-only rule first
2. Operate: Verify one alert against the live site yourself
3. Review: compare evidence against the goal; log cost, errors and near-misses.
4. Adjust or exit: narrow scope, change cadence, or revoke access deliberately.

## Roles and cadence
You own goals, ceilings and gates. Doti owns preparation, watching and drafting. Review weekly while the playbook is new, monthly once three clean cycles are logged.

## Exit criteria
Two consecutive cycles breaking the ceiling, one gate violation, or evidence you cannot verify: any one pauses the playbook for redesign.

## Approval gate
Booking the slot waits for your confirmation unless you pre-authorised exact bounds. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Alert text matched against the live booking page. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A slot booked at a time you cannot attend.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.

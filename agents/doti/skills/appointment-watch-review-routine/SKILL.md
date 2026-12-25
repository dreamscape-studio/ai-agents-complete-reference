---
name: doti-appointment-watch-review-routine
description: Appointment Watching: Review Routine for Doti, grounded in documented capabilities checked 2026-12-25.
---

# Appointment Watching: Review Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for review routine work centred on appointment watching. Documented basis: website watching can check for earlier appointment slots each morning. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Site, service and acceptable date window
- Check cadence and alert threshold
- Booking authority if a slot opens
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Define the window and alert-only rule first
2. Verify one alert against the live site yourself
3. Decide booking authority before a slot appears

## Guardrails specific to this skill
- Design against: A slot booked at a time you cannot attend.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Booking the slot waits for your confirmation unless you pre-authorised exact bounds. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Alert text matched against the live booking page. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A slot booked at a time you cannot attend.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.

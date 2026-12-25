# Troubleshooting Appointment Watching: Nothing Happened

[Doti overview](../README.md) | [Troubleshooting index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for nothing happened work centred on appointment watching. Documented basis: website watching can check for earlier appointment slots each morning. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Symptom
Nothing Happened in the context of appointment watching.

## Likely causes, most common first
- A slot booked at a time you cannot attend.
- Expired or narrowed permission, changed external page, or a stale standing instruction.
- A retry issued while the first attempt was still running, creating a duplicate.

## Checks in order
1. Define the window and alert-only rule first
2. Verify one alert against the live site yourself
3. Decide booking authority before a slot appears

## Fix and escalate
Fix the narrowest cause first and retest with a read-only request. Escalate to official support with timestamps, the exact instruction and the evidence you collected; do not paste secrets into a support thread.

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

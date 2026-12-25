# Phone Number Hygiene Failure Modes: Duplicate Action

[Doti overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for duplicate action work centred on phone number hygiene. Documented basis: signup uses your phone number; carrier rates may apply. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Number stability and carrier plan
- SIM-swap and account-recovery posture
- Who else can see your messages
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Duplicate Action while working on phone number hygiene: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- Account recovery hijacked through the phone number.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Doti resolved confidently in the wrong direction.

## Recovery sequence
1. Confirm message-rate exposure with your carrier
2. Secure the carrier account with a PIN
3. Review lock-screen message previews

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Changing the account number follows official support guidance only. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Carrier and lock-screen settings recorded. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Account recovery hijacked through the phone number.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.

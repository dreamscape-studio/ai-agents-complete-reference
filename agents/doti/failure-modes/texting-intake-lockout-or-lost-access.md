# Texting Intake Failure Modes: Lockout or Lost Access

[Doti overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for lockout or lost access work centred on texting intake. Documented basis: you reach Doti by iMessage on iPhone or RCS on iPhone and Android. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Phone number used for signup and carrier message rates
- What a complete request text contains
- Topics banned from texting (secrets, codes)
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Lockout or Lost Access while working on texting intake: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- A casual text treated as authorisation for a consequential action.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Doti resolved confidently in the wrong direction.

## Recovery sequence
1. Send one complete request with goal, ceiling and deadline in a single text
2. Confirm the acknowledgement restates your constraints
3. Correct any misreading before work starts

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Consequential steps pause for a confirmation text with exact recipient, amount or wording. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Acknowledgement text matching your goal, ceiling and deadline. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A casual text treated as authorisation for a consequential action.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.

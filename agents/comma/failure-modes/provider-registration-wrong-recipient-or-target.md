# Provider App Registration Failure Modes: Wrong Recipient or Target

[Comma overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for wrong recipient or target work centred on provider app registration. Documented basis: some integrations need provider app registration in your name. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Provider, app name and scopes requested
- Who owns the registration if you leave
- Secret storage for client credentials
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Wrong Recipient or Target while working on provider app registration: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- An integration owned by a departed teammate account.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Comma resolved confidently in the wrong direction.

## Recovery sequence
1. Register under an account you control, never a shared one
2. Request minimum scopes and document each one
3. Rotate secrets once to prove you can

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Registering apps or granting scopes in your name is your decision alone. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Registration record with scopes and rotation date. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: An integration owned by a departed teammate account.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

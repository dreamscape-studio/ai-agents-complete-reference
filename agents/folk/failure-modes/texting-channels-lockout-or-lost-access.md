# Texting Channels Failure Modes: Lockout or Lost Access

[Folk overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for lockout or lost access work centred on texting channels. Documented basis: Folk is reached over iMessage, Telegram and WhatsApp plus iOS app and web. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Canonical channel for approvals
- Which chats Folk may see
- Quiet hours per channel
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Lockout or Lost Access while working on texting channels: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- Approvals scattered across three apps with no record.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Folk resolved confidently in the wrong direction.

## Recovery sequence
1. Pick one canonical approval channel and state it
2. Test the same request on two channels and compare
3. Keep sensitive topics off group threads

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Consequential approvals happen on the canonical channel with totals shown. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Channel comparison note with approval rule recorded. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Approvals scattered across three apps with no record.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.

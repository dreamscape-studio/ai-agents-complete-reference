# Optional iOS App Security Audits: Retention and Deletion Audit

[Doti overview](../README.md) | [Security Audits index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for retention and deletion audit work centred on optional ios app. Documented basis: the iOS app adds voice messages, search, reactions and VoiceOver, iOS 18+. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- iOS version and account status
- Voice versus text for your common requests
- Notification and draft-retry settings
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Audit scope
One surface at a time: optional ios app. Write down what is in scope, what is excluded, and what evidence you will accept before you start looking.

## Checks in order
1. Test voice input on one real request and check transcription
2. Search loaded history for a known decision
3. Compare app versus texting for approvals

## Findings and remediation
Record each finding as observed fact, risk, fix and retest date. Revoke first and investigate second when access looks wrong; you can always reconnect deliberately.

## Approval gate
Voice requests for consequential actions get a text confirmation first. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Transcription accuracy note plus search test result. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A voice mishearing turning into a wrong instruction.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.

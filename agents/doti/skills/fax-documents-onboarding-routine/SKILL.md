---
name: doti-fax-documents-onboarding-routine
description: Fax and Document Sending: Onboarding Routine for Doti, grounded in documented capabilities checked 2026-12-25.
---

# Fax and Document Sending: Onboarding Routine

[Doti overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for onboarding routine work centred on fax and document sending. Documented basis: terms describe transmitting documents by fax at your direction. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Recipient fax number verified from an official source
- Document version and page count
- Proof of transmission required
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Confirm the number through a second channel
2. Review the exact document version before sending
3. Keep the transmission report with your records

## Guardrails specific to this skill
- Design against: Sensitive documents faxed to a mistyped number.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Sending documents waits for your yes on recipient and version. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Transmission report filed with the sent version. Check it against the source system, not against Doti's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Sensitive documents faxed to a mistyped number.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.

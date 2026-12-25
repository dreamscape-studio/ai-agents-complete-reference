# Fax and Document Sending Prompt: Correction Request

[Doti overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for correction request work centred on fax and document sending. Documented basis: terms describe transmitting documents by fax at your direction. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Copy-ready prompt
```text
Handle this with Doti: correction request for fax and document sending.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone]. Ceiling: [money / usage / messages].
Context you may use: [named sources only]. Approval gate: show me the exact recipient, total or wording before sending, paying, booking or submitting.
Finish with evidence I can verify outside Doti. If you cannot complete it, stop and report what you tried and the safest next option. Mark unknowns as unknown; do not guess.
```

## Fill in well
- Recipient fax number verified from an official source
- Document version and page count
- Proof of transmission required
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: Sensitive documents faxed to a mistyped number.

## Weaker version to avoid
"Just handle fax and document sending for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

## Approval gate
Sending documents waits for your yes on recipient and version. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Transmission report filed with the sent version. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Sensitive documents faxed to a mistyped number.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.

# Age and Content Safety Prompt: Handoff Note Request

[Folk overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for handoff note request work centred on age and content safety. Documented basis: character chats are 18+ with age check and never explicit; general eligibility 13+ with guardian permission under 18. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Copy-ready prompt
```text
Handle this with Folk: handoff note request for age and content safety.
Goal: [one-sentence outcome]. Deadline: [date, time, timezone]. Ceiling: [money / usage / messages].
Context you may use: [named sources only]. Approval gate: show me the exact recipient, total or wording before sending, paying, booking or submitting.
Finish with evidence I can verify outside Folk. If you cannot complete it, stop and report what you tried and the safest next option. Mark unknowns as unknown; do not guess.
```

## Fill in well
- Who uses the account and their ages
- Character features appropriate per user
- Household rules for shared devices
- Replace every bracket; an unfilled ceiling invites the failure this prompt guards against: A minor accessing 18+ character features on a shared device.

## Weaker version to avoid
"Just handle age and content safety for me" - no ceiling, no gate, no evidence, and no way to tell a good result from a confident one.

## Approval gate
Changing age or safety settings is an adult account-holder decision. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Account age settings recorded. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A minor accessing 18+ character features on a shared device.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.

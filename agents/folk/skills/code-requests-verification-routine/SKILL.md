---
name: folk-code-requests-verification-routine
description: Code Writing Requests: Verification Routine for Folk, grounded in documented capabilities checked 2026-12-25.
---

# Code Writing Requests: Verification Routine

[Folk overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for verification routine work centred on code writing requests. Documented basis: terms describe writing code and using tools on request. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Repository or file scope
- Test command and review standard
- Secrets that must never enter the thread
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Brief with acceptance criteria
2. Require diff and test output
3. Review before using the code anywhere real

## Guardrails specific to this skill
- Design against: Plausible code with a subtle security flaw.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Deploying or merging code waits for your review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Diff reviewed with test evidence. Check it against the source system, not against Folk's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Plausible code with a subtle security flaw.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.

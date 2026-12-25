---
name: comma-github-integration-optimisation-routine
description: GitHub Integration: Optimisation Routine for Comma, grounded in documented capabilities checked 2026-12-25.
---

# GitHub Integration: Optimisation Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for optimisation routine work centred on github integration. Documented basis: repository work can be briefed, reviewed and tracked as tasks. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Repositories in scope and branch protection rules
- Read versus write token scope
- Review checklist for agent-prepared changes
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Connect with the narrowest token that reads issues and diffs
2. Ask for review summaries before any write access
3. Require tests and your read before merge

## Guardrails specific to this skill
- Design against: Agent comments or pushes landing on the wrong repository.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Pushing, merging or commenting publicly waits for your explicit yes. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Review notes tied to commit hashes, not branch names. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Agent comments or pushes landing on the wrong repository.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

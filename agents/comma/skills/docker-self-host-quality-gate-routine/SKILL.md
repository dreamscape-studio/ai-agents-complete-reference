---
name: comma-docker-self-host-quality-gate-routine
description: Docker Compose Self-Hosting: Quality Gate Routine for Comma, grounded in documented capabilities checked 2026-12-25.
---

# Docker Compose Self-Hosting: Quality Gate Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for quality gate routine work centred on docker compose self-hosting. Documented basis: self-hosting runs from public AGPL-3.0 code with Docker Compose. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Host, domain, TLS and backup target
- Which databases hold your data
- Upgrade window and rollback plan
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Bring the stack up empty and prove login, task creation and backup
2. Restore the backup into a throwaway instance before trusting it
3. Pin versions and read release notes before each upgrade

## Guardrails specific to this skill
- Design against: Backups that exist but have never been restored.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Exposing a self-hosted instance to the internet waits for your security review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Restore test record plus version inventory of every service. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Backups that exist but have never been restored.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

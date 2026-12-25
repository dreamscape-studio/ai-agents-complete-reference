# Codex as Worker Data Exports: Retention after Deletion

[Comma overview](../README.md) | [Data Exports index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for retention after deletion work centred on codex as worker. Documented basis: Codex can act as a coding worker per Comma documentation. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Repository, branch rules and test command
- Scope of files the worker may touch
- Review standard for merging
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## What to request
Ask for codex as worker data in a machine-readable format, plus a human-readable summary. If no export path is documented in the overview pages, that absence is itself the finding: mark it NOT VERIFIED and ask support in writing.

## Sequence
1. Brief the worker with failing test or issue, not a vague wish
2. Require a diff plus test output at needs-review
3. Merge only after your own read of the diff

## Completeness check
Count records, spot-check the oldest and newest items, and open the files without Comma. An export you cannot open is not an exit plan.

## Approval gate
Merging, pushing or deploying worker output waits for your explicit yes. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Diff, test output and your merge decision recorded on the task. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Worker changes merged on summary while tests were never run.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

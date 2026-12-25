# Model Choice per Role Data Exports: Export Completeness Check

[Comma overview](../README.md) | [Data Exports index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for export completeness check work centred on model choice per role. Documented basis: models can be chosen per role, hosted or your own key. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which roles exist (planner, worker, reviewer) in your setup
- Cost ceiling per role
- Quality bar each role must meet
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## What to request
Ask for model choice per role data in a machine-readable format, plus a human-readable summary. If no export path is documented in the overview pages, that absence is itself the finding: mark it NOT VERIFIED and ask support in writing.

## Sequence
1. Assign the cheapest adequate model to routine roles first
2. Compare outputs on the same five tasks before upgrading a role
3. Record cost per task type for two weeks

## Completeness check
Count records, spot-check the oldest and newest items, and open the files without Comma. An export you cannot open is not an exit plan.

## Approval gate
Switching a role to a paid own-key model needs your yes with the rate shown. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Cost-per-task log by role with quality notes. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Premium models doing routine work while credits drain unnoticed.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

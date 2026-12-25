# Claude Code as Worker Checklist: After an Update

[Comma overview](../README.md) | [Checklists index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for after an update work centred on claude code as worker. Documented basis: Claude Code can act as a coding worker per Comma documentation. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Repository, branch rules and test command
- Areas that are off-limits (auth, billing, migrations)
- Definition of done for the change
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Checklist: after an update
- [ ] Write the brief with acceptance criteria and forbidden paths
- [ ] Ask for plan first on anything touching data or auth
- [ ] Review the diff file by file, not the summary
- [ ] Ceiling and deadline restated in the current thread or task.
- [ ] Gate confirmed: consequential steps wait for your explicit yes.
- [ ] Evidence location named before work starts.

## If an item fails
Stop at that item. A checklist you override silently is worse than none, because it manufactures confidence.

## Approval gate
Any change to auth, billing or data paths pauses for your approval before execution. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Reviewed diff with test evidence and open risks listed. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A plausible refactor that quietly changes behaviour outside the brief.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

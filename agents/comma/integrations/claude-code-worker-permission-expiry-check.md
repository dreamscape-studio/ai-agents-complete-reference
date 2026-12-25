# Claude Code as Worker Integrations: Permission Expiry Check

[Comma overview](../README.md) | [Integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for permission expiry check work centred on claude code as worker. Documented basis: Claude Code can act as a coding worker per Comma documentation. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Repository, branch rules and test command
- Areas that are off-limits (auth, billing, migrations)
- Definition of done for the change
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Connect in this order
1. Write the brief with acceptance criteria and forbidden paths
2. Ask for plan first on anything touching data or auth
3. Review the diff file by file, not the summary

## Scope discipline
Grant the narrowest scope that completes one real task, run that task, then decide whether wider access earned its place. Record what you connected, when, and with what scope in your own register outside Comma.

## Verify and disconnect
Prove the connection works with a read-only question whose answer you already know. Then rehearse disconnecting: revoke in Comma and, where the provider allows, in the provider's own security page, and confirm the next request fails cleanly.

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

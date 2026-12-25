# Docker Compose Self-Hosting Integrations: Data-flow Mapping

[Comma overview](../README.md) | [Integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for data-flow mapping work centred on docker compose self-hosting. Documented basis: self-hosting runs from public AGPL-3.0 code with Docker Compose. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Host, domain, TLS and backup target
- Which databases hold your data
- Upgrade window and rollback plan
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Connect in this order
1. Bring the stack up empty and prove login, task creation and backup
2. Restore the backup into a throwaway instance before trusting it
3. Pin versions and read release notes before each upgrade

## Scope discipline
Grant the narrowest scope that completes one real task, run that task, then decide whether wider access earned its place. Record what you connected, when, and with what scope in your own register outside Comma.

## Verify and disconnect
Prove the connection works with a read-only question whose answer you already know. Then rehearse disconnecting: revoke in Comma and, where the provider allows, in the provider's own security page, and confirm the next request fails cleanly.

## Approval gate
Exposing a self-hosted instance to the internet waits for your security review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Restore test record plus version inventory of every service. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Backups that exist but have never been restored.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

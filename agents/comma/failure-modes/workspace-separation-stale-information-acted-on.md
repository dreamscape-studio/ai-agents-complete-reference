# Workspace Separation Failure Modes: Stale Information Acted on

[Comma overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for stale information acted on work centred on workspace separation. Documented basis: workspaces separate contexts, cloud computers and access. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Contexts that must never mix (client, personal, team)
- Shared versus private workspaces
- Naming convention everyone follows
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Stale Information Acted on while working on workspace separation: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- Client data surfacing in a personal briefing.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Comma resolved confidently in the wrong direction.

## Recovery sequence
1. Map every connected account to exactly one workspace
2. Test that a task in one workspace cannot see another
3. Audit membership monthly

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Moving data or members between workspaces waits for owner approval. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Workspace map with account assignments and audit date. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Client data surfacing in a personal briefing.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

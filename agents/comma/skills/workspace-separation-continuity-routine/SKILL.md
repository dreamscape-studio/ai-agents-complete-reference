---
name: comma-workspace-separation-continuity-routine
description: "Workspace Separation: Continuity Routine for Comma, grounded in documented capabilities checked 2026-12-25."
---

# Workspace Separation: Continuity Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for continuity routine work centred on workspace separation. Documented basis: workspaces separate contexts, cloud computers and access. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Contexts that must never mix (client, personal, team)
- Shared versus private workspaces
- Naming convention everyone follows
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Map every connected account to exactly one workspace
2. Test that a task in one workspace cannot see another
3. Audit membership monthly

## Guardrails specific to this skill
- Design against: Client data surfacing in a personal briefing.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Moving data or members between workspaces waits for owner approval. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Workspace map with account assignments and audit date. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Client data surfacing in a personal briefing.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.


## Worked example

**Input.** You message Comma: "Audit this with me: continuity routine work centred on workspace separation. Read-only first, one account at a time; list exactly what is connected, what scope it holds, and what you recommend revoking, by Wednesday 27 January, before 20:00. Change nothing until I say so."

**Run.** For continuity routine work centred on workspace separation, Comma works the skill in order: (1) Map every connected account to exactly one workspace; (2) Test that a task in one workspace cannot see another; (3) Audit membership monthly. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a register entry per connection: account, scope granted, date granted, last used, and revoke/keep decision, tied to this job (continuity routine work centred on workspace separation), plus a plain statement of anything still open. That matches this skill's evidence bar: Workspace map with account assignments and audit date. Check it against the source system, not against Comma's own summary of itself.

## Failure modes and recovery

- **Client data surfacing in a personal briefing — the named risk for workspace separation: continuity routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A connected account is the wrong one (personal vs work/family) and data lands in the wrong place.** Recovery: Name the exact account in the brief and verify the connected identity on the provider page before first use.
- **Proactive messages arrive inside quiet hours or after a stop request.** Recovery: Restate quiet hours and the stop word in-thread, pause the routine, and check channel settings before resuming.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in workspace separation: continuity routine, that means 'continuity routine work centred on workspace separation' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm a revoked connection really fails on a low-stakes test, not just in the settings list.
- [ ] Re-open the provider's own permissions page and confirm scope matches your register, not the agent's list.
- [ ] Evidence for workspace separation: continuity routine is present and checked at the source: Workspace map with account assignments and audit date.
- [ ] Inputs for workspace separation: continuity routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in workspace separation: continuity routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Exit readiness: keep your own register of connections and copies of confirmations so you can leave or survive a shutdown.
- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.
- Widening access is a decision with consequences, never a setup checkbox clicked to make an error go away.
- Comma-specific, applied to workspace separation: continuity routine: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.

## Capability grounding

For workspace separation: continuity routine (continuity routine work centred on workspace separation), this skill rests on documented Comma capability: a cloud computer per workspace that keeps working when your Mac is closed, and browser/files/connected-computer use that is read-only until you allow more (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

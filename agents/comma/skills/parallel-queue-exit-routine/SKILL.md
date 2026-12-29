---
name: comma-parallel-queue-exit-routine
description: "Parallel Task Queue: Exit Routine for Comma, grounded in documented capabilities checked 2026-12-25."
---

# Parallel Task Queue: Exit Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for exit routine work centred on parallel task queue. Documented basis: multiple persistent tasks can run while you review others. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Maximum concurrent tasks you can actually review
- Priority rule when tasks compete for credits
- Which tasks may never run unattended
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Cap concurrency at your review capacity, not the plan limit
2. Order the queue by deadline and gate readiness
3. Review needs-review items in one daily pass

## Guardrails specific to this skill
- Design against: Ten tasks finishing at once and none reviewed properly.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Starting a new consequential task while gates are unreviewed needs your call. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Queue snapshot showing states, ages and credit burn. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Ten tasks finishing at once and none reviewed properly.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.


## Worked example

**Input.** You message Comma: "Set this up as a persistent task: exit routine work centred on parallel task queue. One-sentence outcome, deadline the evening before 22 May, explicit ceiling, and it pauses at needs-review before anything consequential. Show me the brief back before starting."

**Run.** For exit routine work centred on parallel task queue, Comma works the skill in order: (1) Cap concurrency at your review capacity, not the plan limit; (2) Order the queue by deadline and gate readiness; (3) Review needs-review items in one daily pass. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the task record itself: outcome, state (in-progress/needs-review/done), ceiling, deadline with timezone, and the evidence attached at close, tied to this job (exit routine work centred on parallel task queue), plus a plain statement of anything still open. That matches this skill's evidence bar: Queue snapshot showing states, ages and credit burn. Check it against the source system, not against Comma's own summary of itself.

## Failure modes and recovery

- **Ten tasks finishing at once and none reviewed properly — the named risk for parallel task queue: exit routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **The task record and the chat thread diverge, and two devices show two different truths.** Recovery: Keep intermediate state in the task only; chat carries pointers to it, not the state itself.
- **Scope creep: a connection granted for one task quietly holds write access to mail, files, or calendar it never needed.** Recovery: Review scopes against the task that justified them; downgrade to read-only or revoke, then re-test the task still works.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in parallel task queue: exit routine, that means 'exit routine work centred on parallel task queue' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Open the task record and match state, ceiling, and deadline against the brief you approved.
- [ ] Check the attached evidence at its source (link, diff, receipt), not the task's own summary of itself.
- [ ] Evidence for parallel task queue: exit routine is present and checked at the source: Queue snapshot showing states, ages and credit burn.
- [ ] Inputs for parallel task queue: exit routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in parallel task queue: exit routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- A standing rule created by one task is reviewed before it governs the next ten.
- A task brief never contains secrets; credentials live in the platform's vault/connect flow, referenced, not pasted.
- Intermediate state belongs in the task record, visible across devices, not only in one chat thread.
- Comma-specific, applied to parallel task queue: exit routine: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- Passwords, one-time codes, and recovery keys never go into chat; use the official connect flow or vault only.

## Capability grounding

For parallel task queue: exit routine (exit routine work centred on parallel task queue), this skill rests on documented Comma capability: persistent tasks with in-progress, needs-review and done states, plus proactive briefings/routines and event-watching Loops (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

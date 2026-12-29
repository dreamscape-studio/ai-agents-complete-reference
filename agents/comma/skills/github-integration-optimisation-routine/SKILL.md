---
name: comma-github-integration-optimisation-routine
description: "GitHub Integration: Optimisation Routine for Comma, grounded in documented capabilities checked 2026-12-25."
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


## Worked example

**Input.** You message Comma: "Run this as a bounded task: optimisation routine work centred on github integration. Work on a branch/copy, show me the diff and test results before anything merges or deploys, and stop at needs-review by Wednesday 31 March, before 18:00."

**Run.** For optimisation routine work centred on github integration, Comma works the skill in order: (1) Connect with the narrowest token that reads issues and diffs; (2) Ask for review summaries before any write access; (3) Require tests and your read before merge. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a diff or pull request link with test output, files changed, and what was explicitly not tested, tied to this job (optimisation routine work centred on github integration), plus a plain statement of anything still open. That matches this skill's evidence bar: Review notes tied to commit hashes, not branch names. Check it against the source system, not against Comma's own summary of itself.

## Failure modes and recovery

- **Agent comments or pushes landing on the wrong repository — the named risk for github integration: optimisation routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **An automated fix touches files outside the agreed scope, and the diff quietly grows.** Recovery: Bound the task to named paths, review the full diff file list, and reject out-of-scope changes rather than cherry-picking silently.
- **Proactive messages arrive inside quiet hours or after a stop request.** Recovery: Restate quiet hours and the stop word in-thread, pause the routine, and check channel settings before resuming.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in github integration: optimisation routine, that means 'optimisation routine work centred on github integration' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm no secrets, customer data, or out-of-scope files appear in the final diff.
- [ ] Read the diff yourself and match files changed against the agreed scope.
- [ ] Evidence for github integration: optimisation routine is present and checked at the source: Review notes tied to commit hashes, not branch names.
- [ ] Inputs for github integration: optimisation routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in github integration: optimisation routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Secrets and keys never enter the repo, chat, or task text; use the platform's secret store and rotate anything exposed.
- Production credentials and customer data never enter a delegated coding task, even for debugging.
- Merging, deploying, publishing, or widening repo access waits for your explicit yes on the actual diff.
- Comma-specific, applied to github integration: optimisation routine: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.

## Capability grounding

For github integration: optimisation routine (optimisation routine work centred on github integration), this skill rests on documented Comma capability: persistent tasks with in-progress, needs-review and done states, plus proactive briefings/routines and event-watching Loops (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

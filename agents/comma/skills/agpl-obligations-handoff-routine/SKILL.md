---
name: comma-agpl-obligations-handoff-routine
description: "AGPL-3.0 Obligations: Handoff Routine for Comma, grounded in documented capabilities checked 2026-12-25."
---

# AGPL-3.0 Obligations: Handoff Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for handoff routine work centred on agpl-3.0 obligations. Documented basis: the public code is AGPL-3.0; modified network use carries obligations. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Whether you modify the code or run it as-is
- Who can access your instance
- Whether you offer it to others as a service
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Record your use pattern in plain language
2. Check obligations against that pattern with qualified advice if unsure
3. Keep licence notices intact in any distribution

## Guardrails specific to this skill
- Design against: Assuming open source means no obligations, or that it certifies security.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Publishing a modified version or offering it as a service needs a deliberate licence decision. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Written record of your use pattern and the advice you relied on. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Assuming open source means no obligations, or that it certifies security.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.


## Worked example

**Input.** You message Comma: "Run this as a bounded task: handoff routine work centred on agpl-3.0 obligations. Work on a branch/copy, show me the diff and test results before anything merges or deploys, and stop at needs-review by Wednesday 20 January evening."

**Run.** For handoff routine work centred on agpl-3.0 obligations, Comma works the skill in order: (1) Record your use pattern in plain language; (2) Check obligations against that pattern with qualified advice if unsure; (3) Keep licence notices intact in any distribution. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a diff or pull request link with test output, files changed, and what was explicitly not tested, tied to this job (handoff routine work centred on agpl-3.0 obligations), plus a plain statement of anything still open. That matches this skill's evidence bar: Written record of your use pattern and the advice you relied on. Check it against the source system, not against Comma's own summary of itself.

## Failure modes and recovery

- **Assuming open source means no obligations, or that it certifies security — the named risk for agpl-3.0 obligations: handoff routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A licence obligation (for example AGPL network-use terms) is missed because the code was treated as 'just open source'.** Recovery: Record the licence of every component touched and check obligations before modifying, hosting, or redistributing.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in agpl-3.0 obligations: handoff routine, that means 'handoff routine work centred on agpl-3.0 obligations' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Re-run or inspect test output from the target environment, and note what remains NOT TESTED.
- [ ] Confirm no secrets, customer data, or out-of-scope files appear in the final diff.
- [ ] Evidence for agpl-3.0 obligations: handoff routine is present and checked at the source: Written record of your use pattern and the advice you relied on.
- [ ] Inputs for agpl-3.0 obligations: handoff routine were confirmed before starting, in particular: Your ceiling for this run (money, time or message volume) and the deadline with its timezone.
- [ ] The approval gate held: nothing in agpl-3.0 obligations: handoff routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Secrets and keys never enter the repo, chat, or task text; use the platform's secret store and rotate anything exposed.
- Production credentials and customer data never enter a delegated coding task, even for debugging.
- Merging, deploying, publishing, or widening repo access waits for your explicit yes on the actual diff.
- Comma-specific, applied to agpl-3.0 obligations: handoff routine: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For agpl-3.0 obligations: handoff routine (handoff routine work centred on agpl-3.0 obligations), this skill rests on documented Comma capability: persistent tasks with in-progress, needs-review and done states, plus proactive briefings/routines and event-watching Loops (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

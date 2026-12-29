---
name: comma-watch-mobile-triage-routine
description: "Watch and Mobile Review: Triage Routine for Comma, grounded in documented capabilities checked 2026-12-25."
---

# Watch and Mobile Review: Triage Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for triage routine work centred on watch and mobile review. Documented basis: mobile apps and Apple Watch (watchOS 11+ documented) surface tasks. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- What may be approved from the watch versus phone only
- Notification categories worth interrupting you
- Lock-screen privacy settings
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Limit watch approvals to low-stakes confirmations
2. Tune notifications until only gate decisions interrupt
3. Test a full approval from the phone with totals visible

## Guardrails specific to this skill
- Design against: Approving a payment from a watch face without seeing totals.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Money, sending and booking approvals happen only where full totals are visible. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Notification log showing interruptions versus decisions made. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Approving a payment from a watch face without seeing totals.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.


## Worked example

**Input.** You message Comma: "Watch this for me: triage routine work centred on watch and mobile review. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on Saturday 24 July evening or when I say stop. Quiet hours always apply."

**Run.** For triage routine work centred on watch and mobile review, Comma works the skill in order: (1) Limit watch approvals to low-stakes confirmations; (2) Tune notifications until only gate decisions interrupt; (3) Test a full approval from the phone with totals visible. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (triage routine work centred on watch and mobile review), plus a plain statement of anything still open. That matches this skill's evidence bar: Notification log showing interruptions versus decisions made. Check it against the source system, not against Comma's own summary of itself.

## Failure modes and recovery

- **Approving a payment from a watch face without seeing totals — the named risk for watch and mobile review: triage routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **The brief names activities instead of an outcome, so the task can be 'busy' forever without ever being done.** Recovery: Rewrite the brief as outcome plus evidence of done; if evidence cannot be named, the task is not ready to delegate.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in watch and mobile review: triage routine, that means 'triage routine work centred on watch and mobile review' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Trigger or simulate one known change and confirm the alert matches the source value and time.
- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Evidence for watch and mobile review: triage routine is present and checked at the source: Notification log showing interruptions versus decisions made.
- [ ] Inputs for watch and mobile review: triage routine were confirmed before starting, in particular: What may be approved from the watch versus phone only.
- [ ] The approval gate held: nothing in watch and mobile review: triage routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.
- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.
- Comma-specific, applied to watch and mobile review: triage routine: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- A task brief never contains secrets; credentials live in the platform's vault/connect flow, referenced, not pasted.

## Capability grounding

For watch and mobile review: triage routine (triage routine work centred on watch and mobile review), this skill rests on documented Comma capability: persistent tasks with in-progress, needs-review and done states, plus proactive briefings/routines and event-watching Loops (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

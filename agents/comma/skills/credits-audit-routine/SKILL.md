---
name: comma-credits-audit-routine
description: "Credit Budgeting: Audit Routine for Comma, grounded in documented capabilities checked 2026-12-25."
---

# Credit Budgeting: Audit Routine

[Comma overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for audit routine work centred on credit budgeting. Documented basis: credits display as 1,000 = $1 and do not roll over. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Monthly credit allowance on your plan
- Which activities consume credits (hosted models, background tasks, cloud runtime, storage)
- Your personal ceiling below the plan limit
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Log credit use per task type for the first two weeks
2. Schedule heavy work early in the cycle, not after credits expire
3. Turn off auto top-ups until one full cycle is understood

## Guardrails specific to this skill
- Design against: Credits expiring unused one month and exhausted mid-task the next.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Top-ups and plan upgrades wait for your yes with the new total shown. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Credit ledger reconciled against the plan statement. Check it against the source system, not against Comma's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Credits expiring unused one month and exhausted mid-task the next.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.


## Worked example

**Input.** You message Comma: "Watch this for me: audit routine work centred on credit budgeting. Check at the agreed cadence, alert only when the threshold is crossed, stay silent otherwise, and stop on the evening before 23 April or when I say stop. Quiet hours always apply."

**Run.** For audit routine work centred on credit budgeting, Comma works the skill in order: (1) Log credit use per task type for the first two weeks; (2) Schedule heavy work early in the cycle, not after credits expire; (3) Turn off auto top-ups until one full cycle is understood. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an alert that states what changed, the old and new values, the source, and when it was observed, tied to this job (audit routine work centred on credit budgeting), plus a plain statement of anything still open. That matches this skill's evidence bar: Credit ledger reconciled against the plan statement. Check it against the source system, not against Comma's own summary of itself.

## Failure modes and recovery

- **Credits expiring unused one month and exhausted mid-task the next — the named risk for credit budgeting: audit routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Duplicate alerts for one change arrive on two channels and contradictory actions follow.** Recovery: One alerting channel per watch; other channels get the digest, and every alert carries the observed timestamp.
- **A price drop or bill alert fires on a stale or wrong-variant listing, so the 'saving' is not buyable.** Recovery: Open the source, confirm variant, stock, and total at checkout level before acting; log false alerts with dates and tighten the match rule.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in credit budgeting: audit routine, that means 'audit routine work centred on credit budgeting' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm silence really means no change by checking the source once manually during the first week.
- [ ] Confirm the watcher's expiry/stop rule is recorded and still wanted.
- [ ] Evidence for credit budgeting: audit routine is present and checked at the source: Credit ledger reconciled against the plan statement.
- [ ] Inputs for credit budgeting: audit routine were confirmed before starting, in particular: Which activities consume credits (hosted models, background tasks, cloud runtime, storage).
- [ ] The approval gate held: nothing in credit budgeting: audit routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Alert channels respect the same quiet hours as every other proactive message.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.
- Watch targets are reviewed monthly; a watcher nobody reads is deleted, not muted forever.
- Comma-specific, applied to credit budgeting: audit routine: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.
- A ceiling is a hard stop, not a target: totals above it need a fresh explicit yes with the itemised breakdown visible.

## Capability grounding

For credit budgeting: audit routine (audit routine work centred on credit budgeting), this skill rests on documented Comma capability: persistent tasks with in-progress, needs-review and done states, plus proactive briefings/routines and event-watching Loops (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.

---
name: comma-no-rollover-planning
description: No-Rollover Credit Planning for Comma, centred on credits that do not roll over.
---

# No-Rollover Credit Planning

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for end-of-month credits about to expire unused. It exists because Comma work is organised around credits that do not roll over, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around credits that do not roll over; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce a use-or-lose plan that only funds already-wanted work. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: inventing busywork to spend expiring credits.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Watch this for me: end-of-month credits about to expire unused. Ceiling is £60 total including fees; if the real total is above that, stop and show me the breakdown instead of proceeding. Report by Friday 29 January evening."

**Run.** For end-of-month credits about to expire unused, Comma works the skill in order: (1) Frame the task around credits that do not roll over; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce a use-or-lose plan that only funds already-wanted work. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an itemised total of £60 with fees shown separately, plus the source link or receipt, tied to this job (end-of-month credits about to expire unused), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **Inventing busywork to spend expiring credits — the named risk for no-rollover credit planning.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **The headline price fits the ceiling but fees, taxes, or a renewal term push the real total over it.** Recovery: Require the all-in total before any yes, and re-check the renewal/cancellation terms on the source page, not the summary.
- **A price drop or bill alert fires on a stale or wrong-variant listing, so the 'saving' is not buyable.** Recovery: Open the source, confirm variant, stock, and total at checkout level before acting; log false alerts with dates and tighten the match rule.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in no-rollover credit planning, that means 'end-of-month credits about to expire unused' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Confirm the amount, currency, and billing date match the artifact, not just the agent's summary.
- [ ] Confirm the cancel/renewal date is recorded where you will see it before it passes.
- [ ] Evidence for no-rollover credit planning is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for no-rollover credit planning were confirmed before starting, in particular: The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- [ ] The approval gate held: nothing in no-rollover credit planning was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Never paste full card numbers, one-time codes, or bank logins into chat; use official connect flows only, preferring read-only access.
- Read-only money visibility (balances/transactions) must never be widened to moving money without a separate, deliberate decision.
- Refund and chargeback routes are recorded before paying, while they are still easy to find.
- Comma-specific, applied to no-rollover credit planning: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.

## Capability grounding

No documented Comma capability in [Capabilities](../../capabilities.md) matches 'end-of-month credits about to expire unused' directly, so treat agent support for this exact workflow as NOT VERIFIED; the safety rules in [Safety and privacy](../../safety-and-privacy.md) still apply. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.

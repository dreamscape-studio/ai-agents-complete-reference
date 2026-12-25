---
name: comma-credit-budgeting
description: Credit Budgeting for Comma, centred on credits displayed as 1,000 = $1.
---

# Credit Budgeting

[Comma overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)


## When to use this skill
Use it for a month where background tasks quietly burn credits. It exists because Comma work is organised around credits displayed as 1,000 = $1, so the unit of work is a persistent, reviewable task rather than a single chat reply. Do not use it to bypass an approval gate: spending, sending in your name, booking, cancelling or widening access still waits for your explicit yes.

## Inputs to gather first
- The outcome in one sentence, plus the deadline with its timezone.
- The ceiling that applies: money, credits (documented as 1,000 = $1, no rollover), or your own-key spend.
- Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.

## Workflow
1. Frame the task around credits displayed as 1,000 = $1; name what state it should sit in (in-progress, needs-review or done) at each stage.
2. Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted.
3. Produce a weekly credit ledger split by task type. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth.
4. Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them.
5. Close only against evidence you can verify outside Comma (confirmation, link, diff, receipt or source file).

## Guardrails specific to this skill
- Main failure to design against: discovering the burn at renewal instead of weekly.
- If the task runs on the cloud computer or a connected Mac/Linux machine, state which one, and what files exist there; do not assume local and cloud state match.
- Report credit or own-key cost for this task type during the first two weeks; vague metering is where surprise bills come from.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked against the source, not the agent summary.
- [ ] Cost recorded; standing rule updated if the task revealed a new edge.


## Worked example

**Input.** You message Comma: "Watch this for me: a month where background tasks quietly burn credits. Ceiling is $40 total including fees; if the real total is above that, stop and show me the breakdown instead of proceeding. Report by Monday 04 October, before 20:00."

**Run.** For a month where background tasks quietly burn credits, Comma works the skill in order: (1) Frame the task around credits displayed as 1,000 = $1; name what state it should sit in (in-progress, needs-review or done) at each stage; (2) Set the boundary before starting: read-only first where Comma offers it, narrowest connected scope, named people/services that must not be contacted; (3) Produce a weekly credit ledger split by task type. Keep intermediate state in the task, not only in a chat thread, so another device shows the same truth; (4) Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an itemised total of $40 with fees shown separately, plus the source link or receipt, tied to this job (a month where background tasks quietly burn credits), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.

## Failure modes and recovery

- **Discovering the burn at renewal instead of weekly — the named risk for credit budgeting.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **A 'free' tier quietly converts to paid because the trial end was never recorded.** Recovery: Record trial end and cancel-by dates at sign-up; alert before conversion, not after the charge.
- **Credits or usage burn faster than the plan assumed and the month ends mid-task.** Recovery: Track burn weekly against the ceiling and set a hard stop or top-up decision point in advance.
- **The task sits in needs-review while its deadline passes, because the pause that protects you also blocks progress — in credit budgeting, that means 'a month where background tasks quietly burn credits' looks finished when it is not.** Recovery: Put a review deadline and an escalation channel in the brief itself; if needs-review ages past it, Comma should re-surface the exact decision (recipient, total, wording), not a summary, on the surface you actually check.

## Verification checklist

- [ ] Recompute the total yourself from the source page or receipt, including fees and renewal terms.
- [ ] Confirm the amount, currency, and billing date match the artifact, not just the agent's summary.
- [ ] Evidence for credit budgeting is present and checked at the source: The final step is visibly complete — Pause at needs-review before any consequential step; show totals, recipient and terms, not a summary of them — checked at the source, not from Comma's summary.
- [ ] Inputs for credit budgeting were confirmed before starting, in particular: Which surface will review it (app, Signal, Telegram, iMessage or desktop) and what evidence you will check.
- [ ] The approval gate held: nothing in credit budgeting was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Set one monthly ceiling that counts plan price, credits/top-ups, and purchases together, not three separate budgets.
- Never paste full card numbers, one-time codes, or bank logins into chat; use official connect flows only, preferring read-only access.
- Read-only money visibility (balances/transactions) must never be widened to moving money without a separate, deliberate decision.
- Comma-specific, applied to credit budgeting: Hosted models, background tasks and cloud-computer runtime consume credits and heavy use can exhaust a plan; there is no credit rollover.

## Capability grounding

For credit budgeting (a month where background tasks quietly burn credits), this skill rests on documented Comma capability: model choice per role with your own API key, a ChatGPT or Claude plan, or Comma-hosted models; credits are documented as 1,000 = $1 with no rollover (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact UI labels, quotas and channel parity for this skill beyond the overview pages.

---
Original material for this reference under the repository MIT licence. Comma itself is documented as AGPL-3.0; do not copy its code or text into MIT material. Exact UI labels, quotas and channel parity beyond the overview pages: NOT VERIFIED - check official Comma docs before relying on them.

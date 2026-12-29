---
name: fambot-free-beta-pricing-planning-routine
description: "Free Beta and Future Pricing: Planning Routine for Fambot, grounded in documented capabilities checked 2026-12-25."
---

# Free Beta and Future Pricing: Planning Routine

[Fambot overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

## When to use this
Use it for planning routine work centred on free beta and future pricing. Documented basis: free while in beta with no card; a free and paid tier come later, price unpublished. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Value your family gets weekly
- Price ceiling you would accept
- Features you would lose on a free tier (NOT VERIFIED)
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Workflow
1. Log time saved and misses caught during beta
2. Write your ceiling before pricing is announced
3. Decide from the log when paid tiers appear

## Guardrails specific to this skill
- Design against: Launch-comment price estimates treated as real pricing.
- Keep intermediate state visible and reviewable; do not let the only copy live in one chat thread.
- Report cost or usage for this skill during its first two weeks.

## Approval gate
Paying waits for published pricing and your review of the log. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Value log with a pre-written ceiling. Check it against the source system, not against Fambot's own summary of itself.

## Done checklist
- [ ] Outcome matches the one-sentence goal, or the gap is stated plainly.
- [ ] Evidence checked at the source.
- [ ] Standing rule updated if this run revealed a new edge.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Launch-comment price estimates treated as real pricing.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.


## Worked example

**Input.** You message Fambot: "Watch this for me: planning routine work centred on free beta and future pricing. Ceiling is £60 total including fees; if the real total is above that, stop and show me the breakdown instead of proceeding. Report by Monday 29 March at 09:00."

**Run.** For planning routine work centred on free beta and future pricing, Fambot works the skill in order: (1) Log time saved and misses caught during beta; (2) Write your ceiling before pricing is announced; (3) Decide from the log when paid tiers appear. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back an itemised total of £60 with fees shown separately, plus the source link or receipt, tied to this job (planning routine work centred on free beta and future pricing), plus a plain statement of anything still open. That matches this skill's evidence bar: Value log with a pre-written ceiling. Check it against the source system, not against Fambot's own summary of itself.

## Failure modes and recovery

- **Launch-comment price estimates treated as real pricing — the named risk for free beta and future pricing: planning routine.** Recovery: Design against it up front in the brief for this skill, and if it happens, stop, show the exact state at the source, and only continue after a fresh explicit yes.
- **Credits or usage burn faster than the plan assumed and the month ends mid-task.** Recovery: Track burn weekly against the ceiling and set a hard stop or top-up decision point in advance.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **A surfaced item is mistaken for a handled item: the deadline appears in the evening plan, so everyone assumes someone else signed, paid, or packed it — in free beta and future pricing: planning routine, that means 'planning routine work centred on free beta and future pricing' looks finished when it is not.** Recovery: Assign a named owner (not 'us') and check the item off only after the physical step is done; log the miss with its source email as beta feedback if extraction, not ownership, was the cause.

## Verification checklist

- [ ] Recompute the total yourself from the source page or receipt, including fees and renewal terms.
- [ ] Confirm the amount, currency, and billing date match the artifact, not just the agent's summary.
- [ ] Evidence for free beta and future pricing: planning routine is present and checked at the source: Value log with a pre-written ceiling.
- [ ] Inputs for free beta and future pricing: planning routine were confirmed before starting, in particular: Features you would lose on a free tier (NOT VERIFIED).
- [ ] The approval gate held: nothing in free beta and future pricing: planning routine was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Refund and chargeback routes are recorded before paying, while they are still easy to find.
- A ceiling is a hard stop, not a target: totals above it need a fresh explicit yes with the itemised breakdown visible.
- Set one monthly ceiling that counts plan price, credits/top-ups, and purchases together, not three separate budgets.
- Fambot-specific, applied to free beta and future pricing: planning routine: Connecting family email/calendar exposes children's school and routine information; family details go to AI providers in the USA and are deleted within 30 days per Fambot, with independent audit NOT VERIFIED.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.

## Capability grounding

For free beta and future pricing: planning routine (planning routine work centred on free beta and future pricing), this skill rests on documented Fambot capability: a read-only posture: Fambot states it does not send email or edit calendars without permission, so signing, sending, paying and confirming stay with the parent; no forwarding/tagging/screenshots are required after connection per the official FAQ (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: Apple Calendar, Outlook, iCloud and WhatsApp availability for a new user (Gmail and Google Calendar are the documented integrations today), beta pricing/limits, country availability, and any published accuracy benchmark.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.

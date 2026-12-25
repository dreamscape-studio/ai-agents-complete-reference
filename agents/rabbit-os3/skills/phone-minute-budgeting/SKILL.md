---
name: rabbit-os3-phone-minute-budgeting
description: Phone minute budgeting for rabbit OS3 — use when you use OS3 phone calls to standard US/Canada numbers.
---

# rabbit OS3 skill — Phone minute budgeting

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you use OS3 phone calls to standard US/Canada numbers.

## Procedure

1. Script the call goal, facts and walk-away point
2. Keep calls well under the 15-minute maximum
3. Log minutes against plan or free allowance

## Boundary

Calls are for standard numbers only; emergencies and premium lines are out of scope.

## Evidence of done

Call script plus minutes logged per call.

## Worked example

Illustrative scenario (invented details): a restaurant that only takes phone reservations, needed for a table of six on Friday. The job: You use OS3 phone calls to standard US/Canada numbers.

- **Input — Connected computer for phone minute budgeting:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Script the call goal, facts and walk-away point" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — script the call goal, facts and walk-away point; then keep calls well under the 15-minute maximum; then log minutes against plan or free allowance.

Output (evidence of done): call script plus minutes logged per call. In this scenario that arrives as the confirmation name/number and exact terms, plus itemised expenses against the cap, dated and checkable against the source in under a minute.

Boundary in play: calls are for standard numbers only; emergencies and premium lines are out of scope. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Log minutes against plan or free allowance" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of phone minute budgeting.
- **Failure:** The errand is completed but on different terms than approved (time, price, substitution). **Recovery:** state acceptable substitutions and price ceilings in advance; anything outside them comes back for approval; here that means pausing phone minute budgeting and confirming connected computer for phone minute budgeting with the owner before continuing.
- **Failure:** Costs (credits, expenses, top-ups) exceed the estimate with no warning. **Recovery:** approve a cap, not an open tab, and require itemised expenses afterwards; in phone minute budgeting specifically, compare the result with the evidence expected (call script plus minutes logged per call) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: call script plus minutes logged per call.
- [ ] Inputs actually used were the ones named (connected computer for phone minute budgeting; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Reconcile itemised expenses against the cap, including credits and top-ups (for phone minute budgeting, against connected computer for phone minute budgeting).
- [ ] Check the confirmation name, time and terms against what you approved (for phone minute budgeting, against connected computer for phone minute budgeting).
- [ ] Boundary held: calls are for standard numbers only; emergencies and premium lines are out of scope.
- [ ] Uncertain, skipped or guessed items in phone minute budgeting are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Spending and booking through a human helper carry the same approval gates and ceilings as any purchase — in phone minute budgeting this protects call script plus minutes logged per call.
- Payment itself stays with you where the documented boundary says so; the agent prepares the decision.
- Only the minimum personal details are shared with third parties, named in advance.
- Skill-specific boundary for phone minute budgeting: calls are for standard numbers only; emergencies and premium lines are out of scope.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents plan usage bounded by weekly and five-hour caps as reported in this reference, with no published task-equivalent allowance; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: money ceilings — plan price, credits and usage count toward one ceiling you set, and usage caps are opaque. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: usage limits are opaque (weekly and five-hour caps, no task-equivalent allowance), so cost per task cannot be predicted from the plan alone. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.

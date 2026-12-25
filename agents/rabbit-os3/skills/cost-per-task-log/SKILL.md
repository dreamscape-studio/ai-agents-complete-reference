---
name: rabbit-os3-cost-per-task-log
description: Cost per task log for rabbit OS3 — use when you cannot tell what OS3 actually costs you.
---

# rabbit OS3 skill — Cost per task log

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you cannot tell what OS3 actually costs you.

## Procedure

1. Record plan, credits, phone minutes and purchases per task for two weeks
2. Compute cost per completed task
3. Drop task types that cost more than they save

## Boundary

Vendor metering is opaque; your own log is the source of truth.

## Evidence of done

Two-week log with cost per completed task by type.

## Worked example

Illustrative scenario (invented details): a small studio closing its books on the last Friday of the month, with one disputed charge in the mix. The job: You cannot tell what OS3 actually costs you.

- **Input — Monthly ceiling:** plan, credits and any purchases counted together, reviewed weekly.
- **Input — Starting point named in the procedure:** "Record plan, credits, phone minutes and purchases per task for two weeks" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — record plan, credits, phone minutes and purchases per task for two weeks; then compute cost per completed task; then drop task types that cost more than they save.

Output (evidence of done): two-week log with cost per completed task by type. In this scenario that arrives as an itemised list with amounts, dates and the running total against the ceiling, dated and checkable against the source in under a minute.

Boundary in play: vendor metering is opaque; your own log is the source of truth. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Record plan, credits, phone minutes and purchases per task for two weeks" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of cost per task log.
- **Failure:** A total is accepted even though the line items sum to a different amount (tax or a discount applied twice). **Recovery:** stop that item, show both figures side by side, and queue it for a human decision instead of forcing a match; here that means pausing cost per task log and confirming monthly ceiling with the owner before continuing.
- **Failure:** A price, credit balance or ceiling quoted earlier has changed by the time the action runs. **Recovery:** re-read the current figure at action time and re-approve if it moved beyond the agreed tolerance; for cost per task log, re-check monthly ceiling against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: two-week log with cost per completed task by type.
- [ ] Inputs actually used were the ones named (monthly ceiling; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Check the final balance or remaining credit against the ceiling you set, not against the agent's summary (for cost per task log, against monthly ceiling).
- [ ] Confirm no duplicate exists by searching the ledger/account for the same amount within seven days (for cost per task log, against monthly ceiling).
- [ ] Boundary held: vendor metering is opaque; your own log is the source of truth.
- [ ] Uncertain, skipped or guessed items in cost per task log are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount — in cost per task log this protects two-week log with cost per completed task by type.
- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step.
- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed.
- Skill-specific boundary for cost per task log: vendor metering is opaque; your own log is the source of truth.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: money ceilings — plan price, credits and usage count toward one ceiling you set, and usage caps are opaque. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: usage limits are opaque (weekly and five-hour caps, no task-equivalent allowance), so cost per task cannot be predicted from the plan alone. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.

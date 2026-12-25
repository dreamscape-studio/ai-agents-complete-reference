---
name: rabbit-os3-long-task-monitoring
description: Long task monitoring for rabbit OS3 — use when a longer task continues after you close the tab (reported behaviour).
---

# rabbit OS3 skill — Long task monitoring

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a longer task continues after you close the tab (reported behaviour).

## Procedure

1. Agree check-in points and a stop condition up front
2. Ask for progress in done/waiting/blocked form
3. Review cost so far at each check-in

## Boundary

Background continuation is not background permission to spend or send.

## Evidence of done

Check-in reports with cost, state and next step.

## Worked example

Illustrative scenario (invented details): a small studio closing its books on the last Friday of the month, with one disputed charge in the mix. The job: A longer task continues after you close the tab (reported behaviour).

- **Input — Monthly ceiling:** plan, credits and any purchases counted together, reviewed weekly.
- **Input — Starting point named in the procedure:** "Agree check-in points and a stop condition up front" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — agree check-in points and a stop condition up front; then ask for progress in done/waiting/blocked form; then review cost so far at each check-in.

Output (evidence of done): check-in reports with cost, state and next step. In this scenario that arrives as an itemised list with amounts, dates and the running total against the ceiling, dated and checkable against the source in under a minute.

Boundary in play: background continuation is not background permission to spend or send. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** A duplicate of an already-recorded charge is entered again under a slightly different description. **Recovery:** search by amount plus date before creating anything new; if a near-match exists, link to it and ask; for long task monitoring, re-check monthly ceiling against the source before re-running.
- **Failure:** A total is accepted even though the line items sum to a different amount (tax or a discount applied twice). **Recovery:** stop that item, show both figures side by side, and queue it for a human decision instead of forcing a match; in long task monitoring specifically, compare the result with the evidence expected (check-in reports with cost, state and next step) and treat any mismatch as this failure.
- **Failure:** A payment destination or bank detail differs from the one on file. **Recovery:** treat any changed destination as a fraud signal: verify through a channel you already trust, never the message that announced the change; in long task monitoring specifically, compare the result with the evidence expected (check-in reports with cost, state and next step) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: check-in reports with cost, state and next step.
- [ ] Inputs actually used were the ones named (monthly ceiling; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm no duplicate exists by searching the ledger/account for the same amount within seven days (for long task monitoring, against monthly ceiling).
- [ ] Recompute at least one total by hand from its line items and compare it with the figure reported (for long task monitoring, against monthly ceiling).
- [ ] Boundary held: background continuation is not background permission to spend or send.
- [ ] Uncertain, skipped or guessed items in long task monitoring are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed — in long task monitoring this protects check-in reports with cost, state and next step.
- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step.
- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount.
- Skill-specific boundary for long task monitoring: background continuation is not background permission to spend or send.

## Capability grounding and NOT VERIFIED

Documented basis: persistent memory/context and skills, with longer tasks able to continue after closing the tab per secondary reporting (see [rabbit OS3 capabilities](../../capabilities.md)), bounded by this rule in [rabbit OS3 safety and privacy](../../safety-and-privacy.md): approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: usage limits are opaque (weekly and five-hour caps, no task-equivalent allowance), so cost per task cannot be predicted from the plan alone. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.

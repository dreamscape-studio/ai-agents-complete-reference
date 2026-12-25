---
name: rabbit-os3-free-tier-trial-design
description: Free tier trial design for rabbit OS3 — use when you start on free hosted usage and free phone minutes.
---

# rabbit OS3 skill — Free tier trial design

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you start on free hosted usage and free phone minutes.

## Procedure

1. Pick five representative low-stakes tasks
2. Define pass/fail before running them
3. Decide on a paid plan only from those results

## Boundary

Free minutes and usage are a trial budget, not a reason to connect everything.

## Evidence of done

Five scored trial tasks and a buy/downgrade/stay-free decision.

## Worked example

Illustrative scenario (invented details): a first week with a connected computer, where trust is being earned on low-stakes tasks. The job: You start on free hosted usage and free phone minutes.

- **Input — Connected computer for free tier trial design:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Pick five representative low-stakes tasks" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — pick five representative low-stakes tasks; then define pass/fail before running them; then decide on a paid plan only from those results.

Output (evidence of done): five scored trial tasks and a buy/downgrade/stay-free decision. In this scenario that arrives as a transcript/log of what ran on which machine, with approvals beside each step, dated and checkable against the source in under a minute.

Boundary in play: free minutes and usage are a trial budget, not a reason to connect everything. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Decide on a paid plan only from those results" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of free tier trial design.
- **Failure:** A long task stalls because the machine slept, went offline or hit a usage cap, and nobody notices. **Recovery:** agree a heartbeat/reporting point and a queue behaviour for offline machines before starting long work; for free tier trial design, re-check connected computer for free tier trial design against the source before re-running.
- **Failure:** Work runs on the wrong machine, mixing personal and work contexts. **Recovery:** name the machine in every brief and require the agent to state which machine it is acting on before it starts; in free tier trial design specifically, compare the result with the evidence expected (five scored trial tasks and a buy/downgrade/stay-free decision) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: five scored trial tasks and a buy/downgrade/stay-free decision.
- [ ] Inputs actually used were the ones named (connected computer for free tier trial design; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Confirm the machine, folder and account touched match the brief (for free tier trial design, against connected computer for free tier trial design).
- [ ] Check that no new permissions, installs or persistent access were left behind after the task (for free tier trial design, against connected computer for free tier trial design).
- [ ] Boundary held: free minutes and usage are a trial budget, not a reason to connect everything.
- [ ] Uncertain, skipped or guessed items in free tier trial design are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Full-access modes are never the default; folder and app scope is the narrowest that lets the task run — in free tier trial design this protects five scored trial tasks and a buy/downgrade/stay-free decision.
- Chats, memory and task content may pass through the provider even when execution is local — keep regulated or secret material out unless that path is acceptable.
- Shared or family machines are excluded unless every user of that machine has agreed to the agent's presence.
- Skill-specific boundary for free tier trial design: free minutes and usage are a trial budget, not a reason to connect everything.

## Capability grounding and NOT VERIFIED

This skill relies on plan usage bounded by weekly and five-hour caps as reported in this reference, with no published task-equivalent allowance, as documented in [rabbit OS3 capabilities](../../capabilities.md). The governing rule from [rabbit OS3 safety and privacy](../../safety-and-privacy.md) is: money ceilings — plan price, credits and usage count toward one ceiling you set, and usage caps are opaque.

NOT VERIFIED: the hybrid cloud design means chats, memory and task content pass through rabbit/model providers even when execution is local. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.

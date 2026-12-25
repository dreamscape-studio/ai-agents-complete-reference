---
name: fleet-dispatch-planner
description: Split a batch of independent tasks across named machines. Use with Simular Sai when this work recurs across apps or has no API.
---

# Fleet dispatch planner

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Split a batch of independent tasks across named machines.

## Machine and trust zone
Run it on its own named cloud computer (one trust zone per machine) so accounts, files and history never mix with other work. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Group tasks by trust zone and app needs.
2. Assign each group to a named machine.
3. Respect the plan's simultaneous-machine limit.
4. Queue approvals centrally.
5. Report per-machine progress and credits.

## Approval boundary
The first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Evidence and review
The artifact must carry source links/values beside every derived figure so review is checking, not re-doing. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a small shop reconciling stock after a weekend of marketplace sales. The job: Split a batch of independent tasks across named machines.

- **Input — Source named in the skill instructions:** "Group tasks by trust zone and app needs" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — group tasks by trust zone and app needs; then assign each group to a named machine; then respect the plan's simultaneous-machine limit. The remaining steps (2 more) run only after that checkpoint.

Output (evidence of done): the artifact must carry source links/values beside every derived figure so review is checking, not re-doing. In this scenario that arrives as a reconciliation between systems with every difference explained by name, dated and checkable against the source in under a minute.

Boundary in play: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Respect the plan's simultaneous-machine limit" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of fleet dispatch planner.
- **Failure:** A supplier changes price, pack size or bank details and the order goes through on old assumptions. **Recovery:** re-confirm price and destination at order time; changed bank details are verified out of band; here that means pausing fleet dispatch planner and confirming source named in the skill instructions with the owner before continuing.
- **Failure:** An exception (damaged, returned, short-shipped) is forced into the normal flow and corrupts the records. **Recovery:** queue exceptions with photos/evidence for a human decision instead of normalising them away; in fleet dispatch planner specifically, compare the result with the evidence expected (the artifact must carry source links/values beside every derived figure so review is checking, not re-doing) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: the artifact must carry source links/values beside every derived figure so review is checking, not re-doing.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Confirm exception items are queued with evidence, not silently closed (for fleet dispatch planner, against source named in the skill instructions).
- [ ] Open one changed listing/order as a customer would see it (for fleet dispatch planner, against source named in the skill instructions).
- [ ] Boundary held: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.
- [ ] Uncertain, skipped or guessed items in fleet dispatch planner are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Supplier bank-detail changes are treated as a fraud signal until verified through a known channel — in fleet dispatch planner this protects the artifact must carry source links/values beside every derived figure so review is checking, not re-doing.
- Customer personal data from orders stays in the order system; it is not copied into chats or spreadsheets unnecessarily.
- Orders, payments and published listing changes are approval-gated with totals and destinations shown.
- Skill-specific boundary for fleet dispatch planner: the first run is watched in VM View end to end; only a correct artifact earns unattended or recurring status.

## Capability grounding and NOT VERIFIED

This skill relies on fleet dispatch — several tasks in parallel, each on its own private cloud computer with isolated sessions and logged-in accounts (Screens), as documented in [Simular Sai capabilities](../../capabilities.md). The governing rule from [Simular Sai safety and privacy](../../safety-and-privacy.md) is: draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: neuro-symbolic replay savings (90% fewer tokens, ~1.5x fewer model calls) are vendor-reported and NOT independently verified here. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.

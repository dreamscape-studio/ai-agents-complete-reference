---
name: rabbit-os3-destructive-action-rehearsal
description: Destructive action rehearsal for rabbit OS3 — use when a task will delete, overwrite or send in bulk.
---

# rabbit OS3 skill — Destructive action rehearsal

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a task will delete, overwrite or send in bulk.

## Procedure

1. Rehearse on copies or a draft audience
2. Count affected items
3. Require the count in the approval request

## Boundary

Bulk actions hide individual mistakes; counts expose them.

## Evidence of done

Rehearsal result with exact affected-item count.

## Worked example

Illustrative scenario (invented details): a first week with a connected computer, where trust is being earned on low-stakes tasks. The job: A task will delete, overwrite or send in bulk.

- **Input — Connected computer for destructive action rehearsal:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Rehearse on copies or a draft audience" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — rehearse on copies or a draft audience; then count affected items; then require the count in the approval request.

Output (evidence of done): rehearsal result with exact affected-item count. In this scenario that arrives as a short report naming machine, folder, commands/actions taken and what was left unchanged, dated and checkable against the source in under a minute.

Boundary in play: bulk actions hide individual mistakes; counts expose them. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Rehearse on copies or a draft audience" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of destructive action rehearsal.
- **Failure:** A proposed command deletes, overwrites, installs or changes permissions beyond what the task needs. **Recovery:** preview every command in plain text, approve read-only inspection first, and refuse destructive verbs on a first approval; for destructive action rehearsal, re-check connected computer for destructive action rehearsal against the source before re-running.
- **Failure:** A long task stalls because the machine slept, went offline or hit a usage cap, and nobody notices. **Recovery:** agree a heartbeat/reporting point and a queue behaviour for offline machines before starting long work; for destructive action rehearsal, re-check connected computer for destructive action rehearsal against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: rehearsal result with exact affected-item count.
- [ ] Inputs actually used were the ones named (connected computer for destructive action rehearsal; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Read the transcript/log of what actually ran, not only the summary of what was intended (for destructive action rehearsal, against connected computer for destructive action rehearsal).
- [ ] Check that no new permissions, installs or persistent access were left behind after the task (for destructive action rehearsal, against connected computer for destructive action rehearsal).
- [ ] Boundary held: bulk actions hide individual mistakes; counts expose them.
- [ ] Uncertain, skipped or guessed items in destructive action rehearsal are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Full-access modes are never the default; folder and app scope is the narrowest that lets the task run — in destructive action rehearsal this protects rehearsal result with exact affected-item count.
- Shared or family machines are excluded unless every user of that machine has agreed to the agent's presence.
- Chats, memory and task content may pass through the provider even when execution is local — keep regulated or secret material out unless that path is acceptable.
- Skill-specific boundary for destructive action rehearsal: bulk actions hide individual mistakes; counts expose them.

## Capability grounding and NOT VERIFIED

This skill relies on persistent memory/context and skills, with longer tasks able to continue after closing the tab per secondary reporting, as documented in [rabbit OS3 capabilities](../../capabilities.md). The governing rule from [rabbit OS3 safety and privacy](../../safety-and-privacy.md) is: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: the hybrid cloud design means chats, memory and task content pass through rabbit/model providers even when execution is local. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.

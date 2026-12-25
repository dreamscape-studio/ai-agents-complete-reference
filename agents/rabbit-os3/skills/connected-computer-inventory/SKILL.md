---
name: rabbit-os3-connected-computer-inventory
description: Connected computer inventory for rabbit OS3 — use when you add or audit a machine reachable through rabbit agent.
---

# rabbit OS3 skill — Connected computer inventory

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you add or audit a machine reachable through rabbit agent.

## Procedure

1. List every connected computer with owner, os and purpose
2. Mark which folders and apps each task may touch
3. Remove or pause machines you no longer recognise

## Boundary

Never connect a shared, employer-owned or borrowed computer without its owner's explicit permission.

## Evidence of done

A dated register naming each machine, its scope and its revocation path.

## Worked example

Illustrative scenario (invented details): a first week with a connected computer, where trust is being earned on low-stakes tasks. The job: You add or audit a machine reachable through rabbit agent.

- **Input — Connected computer for connected computer inventory:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "List every connected computer with owner, os and purpose" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — list every connected computer with owner, os and purpose; then mark which folders and apps each task may touch; then remove or pause machines you no longer recognise.

Output (evidence of done): a dated register naming each machine, its scope and its revocation path. In this scenario that arrives as a short report naming machine, folder, commands/actions taken and what was left unchanged, dated and checkable against the source in under a minute.

Boundary in play: never connect a shared, employer-owned or borrowed computer without its owner's explicit permission. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "List every connected computer with owner, os and purpose" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of connected computer inventory.
- **Failure:** Work runs on the wrong machine, mixing personal and work contexts. **Recovery:** name the machine in every brief and require the agent to state which machine it is acting on before it starts; here that means pausing connected computer inventory and confirming connected computer for connected computer inventory with the owner before continuing.
- **Failure:** A proposed command deletes, overwrites, installs or changes permissions beyond what the task needs. **Recovery:** preview every command in plain text, approve read-only inspection first, and refuse destructive verbs on a first approval; for connected computer inventory, re-check connected computer for connected computer inventory against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: a dated register naming each machine, its scope and its revocation path.
- [ ] Inputs actually used were the ones named (connected computer for connected computer inventory; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Check that no new permissions, installs or persistent access were left behind after the task (for connected computer inventory, against connected computer for connected computer inventory).
- [ ] Read the transcript/log of what actually ran, not only the summary of what was intended (for connected computer inventory, against connected computer for connected computer inventory).
- [ ] Boundary held: never connect a shared, employer-owned or borrowed computer without its owner's explicit permission.
- [ ] Uncertain, skipped or guessed items in connected computer inventory are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Shared or family machines are excluded unless every user of that machine has agreed to the agent's presence — in connected computer inventory this protects a dated register naming each machine, its scope and its revocation path.
- Full-access modes are never the default; folder and app scope is the narrowest that lets the task run.
- Chats, memory and task content may pass through the provider even when execution is local — keep regulated or secret material out unless that path is acceptable.
- Skill-specific boundary for connected computer inventory: never connect a shared, employer-owned or borrowed computer without its owner's explicit permission.

## Capability grounding and NOT VERIFIED

This skill relies on tasks across up to 20 connected computers per account per current support/secondary reporting (earlier launch material said five — check your settings), as documented in [rabbit OS3 capabilities](../../capabilities.md). The governing rule from [rabbit OS3 safety and privacy](../../safety-and-privacy.md) is: least privilege — read-only before write, one machine/folder scope at a time, revoke what you stop using.

NOT VERIFIED: the hybrid cloud design means chats, memory and task content pass through rabbit/model providers even when execution is local. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.

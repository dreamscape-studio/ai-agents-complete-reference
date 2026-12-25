---
name: rabbit-os3-provider-data-boundary
description: Provider data boundary for rabbit OS3 — use when a model provider receives your task content.
---

# rabbit OS3 skill — Provider data boundary

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when a model provider receives your task content.

## Procedure

1. List what each provider sees: prompts, files, memory, call audio
2. Check retention and training terms
3. Route sensitive tasks accordingly

## Boundary

Hybrid cloud design means local execution still exposes content to cloud services.

## Evidence of done

Provider data map with retention terms and unknowns marked.

## Worked example

Illustrative scenario (invented details): an agent with access to a work laptop and a home desktop, asked to prepare a report from files on both. The job: A model provider receives your task content.

- **Input — Connected computer for provider data boundary:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "List what each provider sees: prompts, files, memory, call audio" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — list what each provider sees: prompts, files, memory, call audio; then check retention and training terms; then route sensitive tasks accordingly.

Output (evidence of done): provider data map with retention terms and unknowns marked. In this scenario that arrives as a transcript/log of what ran on which machine, with approvals beside each step, dated and checkable against the source in under a minute.

Boundary in play: hybrid cloud design means local execution still exposes content to cloud services. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Work runs on the wrong machine, mixing personal and work contexts. **Recovery:** name the machine in every brief and require the agent to state which machine it is acting on before it starts; here that means pausing provider data boundary and confirming connected computer for provider data boundary with the owner before continuing.
- **Failure:** A proposed command deletes, overwrites, installs or changes permissions beyond what the task needs. **Recovery:** preview every command in plain text, approve read-only inspection first, and refuse destructive verbs on a first approval; for provider data boundary, re-check connected computer for provider data boundary against the source before re-running.
- **Failure:** A long task stalls because the machine slept, went offline or hit a usage cap, and nobody notices. **Recovery:** agree a heartbeat/reporting point and a queue behaviour for offline machines before starting long work; in provider data boundary specifically, compare the result with the evidence expected (provider data map with retention terms and unknowns marked) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: provider data map with retention terms and unknowns marked.
- [ ] Inputs actually used were the ones named (connected computer for provider data boundary; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Check that no new permissions, installs or persistent access were left behind after the task (for provider data boundary, against connected computer for provider data boundary).
- [ ] Confirm the machine, folder and account touched match the brief (for provider data boundary, against connected computer for provider data boundary).
- [ ] Boundary held: hybrid cloud design means local execution still exposes content to cloud services.
- [ ] Uncertain, skipped or guessed items in provider data boundary are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Full-access modes are never the default; folder and app scope is the narrowest that lets the task run — in provider data boundary this protects provider data map with retention terms and unknowns marked.
- Shared or family machines are excluded unless every user of that machine has agreed to the agent's presence.
- Chats, memory and task content may pass through the provider even when execution is local — keep regulated or secret material out unless that path is acceptable.
- Skill-specific boundary for provider data boundary: hybrid cloud design means local execution still exposes content to cloud services.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents persistent memory/context and skills, with longer tasks able to continue after closing the tab per secondary reporting; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: no secrets in chat — passwords, one-time codes and recovery keys never enter a conversation. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the hybrid cloud design means chats, memory and task content pass through rabbit/model providers even when execution is local. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.

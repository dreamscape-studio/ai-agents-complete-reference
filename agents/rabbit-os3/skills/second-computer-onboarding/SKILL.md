---
name: rabbit-os3-second-computer-onboarding
description: Second computer onboarding for rabbit OS3 — use when you connect an additional computer (reported limit up to 20 per account; check your settings).
---

# rabbit OS3 skill — Second computer onboarding

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you connect an additional computer (reported limit up to 20 per account; check your settings).

## Procedure

1. Connect one machine at a time
2. Run a harmless read-only task
3. Label the machine by role so later tasks name the right target

## Boundary

Do not connect a second machine until the first has behaved correctly for several days.

## Evidence of done

A labelled machine list plus one verified harmless task result.

## Worked example

Illustrative scenario (invented details): a first week with a connected computer, where trust is being earned on low-stakes tasks. The job: You connect an additional computer (reported limit up to 20 per account; check your settings).

- **Input — Connected computer for second computer onboarding:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Connect one machine at a time" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — connect one machine at a time; then run a harmless read-only task; then label the machine by role so later tasks name the right target.

Output (evidence of done): a labelled machine list plus one verified harmless task result. In this scenario that arrives as a short report naming machine, folder, commands/actions taken and what was left unchanged, dated and checkable against the source in under a minute.

Boundary in play: do not connect a second machine until the first has behaved correctly for several days. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Connect one machine at a time" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of second computer onboarding.
- **Failure:** Work runs on the wrong machine, mixing personal and work contexts. **Recovery:** name the machine in every brief and require the agent to state which machine it is acting on before it starts; for second computer onboarding, re-check connected computer for second computer onboarding against the source before re-running.
- **Failure:** A proposed command deletes, overwrites, installs or changes permissions beyond what the task needs. **Recovery:** preview every command in plain text, approve read-only inspection first, and refuse destructive verbs on a first approval; for second computer onboarding, re-check connected computer for second computer onboarding against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: a labelled machine list plus one verified harmless task result.
- [ ] Inputs actually used were the ones named (connected computer for second computer onboarding; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Read the transcript/log of what actually ran, not only the summary of what was intended (for second computer onboarding, against connected computer for second computer onboarding).
- [ ] Check that no new permissions, installs or persistent access were left behind after the task (for second computer onboarding, against connected computer for second computer onboarding).
- [ ] Boundary held: do not connect a second machine until the first has behaved correctly for several days.
- [ ] Uncertain, skipped or guessed items in second computer onboarding are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Chats, memory and task content may pass through the provider even when execution is local — keep regulated or secret material out unless that path is acceptable — in second computer onboarding this protects a labelled machine list plus one verified harmless task result.
- Shared or family machines are excluded unless every user of that machine has agreed to the agent's presence.
- Full-access modes are never the default; folder and app scope is the narrowest that lets the task run.
- Skill-specific boundary for second computer onboarding: do not connect a second machine until the first has behaved correctly for several days.

## Capability grounding and NOT VERIFIED

Documented basis: tasks across up to 20 connected computers per account per current support/secondary reporting (earlier launch material said five — check your settings) (see [rabbit OS3 capabilities](../../capabilities.md)), bounded by this rule in [rabbit OS3 safety and privacy](../../safety-and-privacy.md): least privilege — read-only before write, one machine/folder scope at a time, revoke what you stop using.

NOT VERIFIED: the hybrid cloud design means chats, memory and task content pass through rabbit/model providers even when execution is local. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.

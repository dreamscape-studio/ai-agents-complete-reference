---
name: project-context-briefs
description: "Project Context Briefs skill."
---

# Poke — Project Context Briefs

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Maintain a living one-paragraph brief per project so any task starts from current state.

## When to use it

Use this skill when: maintain a living one-paragraph brief per project so any task starts from current state.

## Inputs to give Poke

Project goal, status, next milestone, blockers

## Method

1. Update the brief at each milestone.
2. Ask Poke to quote it back before tasks.
3. Archive finished projects out of memory.
4. Keep blockers named, not implied.

## Guardrail

Stale project briefs cause confident work on dead priorities.

## Done when

Tasks that start from today, not last month.

## Copy-ready starter

```text
Help me with: project context briefs. Inputs: Project goal, status, next milestone, blockers. Ask me before spending, sending, or booking anything. Report back with: tasks that start from today, not last month.
```

## Worked example

Illustrative scenario (invented details): a overloaded fortnight where something has to give, but everything looks important. The job: Maintain a living one-paragraph brief per project so any task starts from current state.

- **Input — Project goal:** the outcome stated in one sentence at the top of the brief.
- **Input — Status:** the narrow version covering Lena Fischer's items only, widened later if it works.
- **Input — Next milestone:** short bullet list, plain language, no jargon, decisions first.
- **Input — Blockers:** the narrow version covering Maya Chen's items only, widened later if it works.

Run: Poke works the method in order — update the brief at each milestone; then ask Poke to quote it back before tasks; then archive finished projects out of memory. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): tasks that start from today, not last month. In this scenario that arrives as a realistic week shape with buffers and the first thing to drop if it slips, dated and checkable against the source in under a minute.

Boundary in play: stale project briefs cause confident work on dead priorities. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Archive finished projects out of memory" goes wrong in that the destructive step catches items outside the intended set because the selection rule matched more than expected. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of project context briefs.
- **Failure:** Other people's commitments are rearranged in the plan without telling them. **Recovery:** anything affecting others is a proposal until they confirm; the plan marks it as unconfirmed; in project context briefs specifically, compare the result with the evidence expected (tasks that start from today, not last month) and treat any mismatch as this failure.
- **Failure:** The plan is built on best-case timings and collapses at the first delay. **Recovery:** plan from worst realistic timings, keep one buffer block unbooked, and decide in advance what drops first; in project context briefs specifically, compare the result with the evidence expected (tasks that start from today, not last month) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: tasks that start from today, not last month.
- [ ] Inputs actually used were the ones named (Project goal; status; next milestone) — nothing extra was pulled in.
- [ ] Confirm the cut list is explicit and the remaining load fits the hours available (for project context briefs, against project goal).
- [ ] Verify unconfirmed items are marked as such, not presented as settled (for project context briefs, against project goal).
- [ ] Boundary held: stale project briefs cause confident work on dead priorities.
- [ ] Uncertain, skipped or guessed items in project context briefs are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Plans affecting other people, money or bookings are proposals until approved/confirmed by those involved — in project context briefs this protects tasks that start from today, not last month.
- Personal context used for planning stays private; shared versions contain only what others need.
- Rest and recovery are planned commitments, not the residue after everything else.
- Skill-specific boundary for project context briefs: stale project briefs cause confident work on dead priorities.

## Capability grounding and NOT VERIFIED

Documented basis: proactive updates based on connected services and memory (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

---
name: memory-export-habit
description: "Memory Export Habit skill."
---

# Poke — Memory Export Habit

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Keep your own copy of rules, watches, and confirmations so leaving Poke is a decision, not a hostage situation.

## When to use it

Use this skill when: keep your own copy of rules, watches, and confirmations so leaving Poke is a decision, not a hostage situation.

## Inputs to give Poke

Rules, Recipes list, confirmations, connection register

## Method

1. Export or copy monthly.
2. Store outside Poke and outside chat.
3. Test that the copy is readable.
4. Update after big changes.

## Guardrail

What you cannot export, you do not fully own.

## Done when

Exit readiness at all times.

## Copy-ready starter

```text
Help me with: memory export habit. Inputs: Rules, Recipes list, confirmations, connection register. Ask me before spending, sending, or booking anything. Report back with: exit readiness at all times.
```

## Worked example

Illustrative scenario (invented details): connecting a second mailbox and a calendar to an agent that already has one account, without widening access by accident. The job: Keep your own copy of rules, watches, and confirmations so leaving Poke is a decision, not a hostage situation.

- **Input — Rules:** the written rules in the brief; anything ambiguous is queued, not guessed.
- **Input — Recipes list:** the current list of 42 items, frozen at the start of the run.
- **Input — Confirmations:** confirmation number plus a screenshot/link that can be checked in under a minute.
- **Input — Connection register:** the current list of 8 items, frozen at the start of the run.

Run: Poke works the method in order — export or copy monthly; then store outside Poke and outside chat; then test that the copy is readable. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): exit readiness at all times. In this scenario that arrives as a before/after list of connections and scopes, with dormant items flagged, dated and checkable against the source in under a minute.

Boundary in play: what you cannot export, you do not fully own. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Export or copy monthly" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of memory export habit.
- **Failure:** A connection is granted broader scope than the task needs (full mailbox instead of one folder, write instead of read). **Recovery:** grant the narrowest scope first, test, and widen only against a named need; record what was granted and why; here that means pausing memory export habit and confirming rules with the owner before continuing.
- **Failure:** A sign-in prompt or approval request is actually phishing dressed as the service. **Recovery:** reach the service through its known address/app yourself; never approve a sign-in you did not just initiate; in memory export habit specifically, compare the result with the evidence expected (exit readiness at all times) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: exit readiness at all times.
- [ ] Inputs actually used were the ones named (Rules; Recipes list; confirmations) — nothing extra was pulled in.
- [ ] Confirm a revoked connection actually fails when tested, rather than trusting the settings screen (for memory export habit, against rules).
- [ ] List active connections/sessions in the service itself and match them against your register (for memory export habit, against rules).
- [ ] Boundary held: what you cannot export, you do not fully own.
- [ ] Uncertain, skipped or guessed items in memory export habit are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Keep your own register of what is connected and your own copies of critical records, so exit is always possible — in memory export habit this protects exit readiness at all times.
- Least privilege by default: read-only before write, one account at a time, narrow scopes, revoke what you stop using.
- Passwords, one-time codes and recovery keys never go into chat, prompts or shared documents.
- Skill-specific boundary for memory export habit: what you cannot export, you do not fully own.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents proactive updates based on connected services and memory; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: least privilege — read-only before write, one account at a time, narrow scopes, revoke what you stop using. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

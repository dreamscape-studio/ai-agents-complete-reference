---
name: memory-correction-routine
description: "Memory Correction Routine skill."
---

# Poke — Memory Correction Routine

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Periodically review and correct what Poke remembers about preferences, people, and projects.

## When to use it

Use this skill when: periodically review and correct what Poke remembers about preferences, people, and projects.

## Inputs to give Poke

Memory list, corrections, deletions

## Method

1. Ask for the full memory list monthly.
2. Correct facts, delete stale ones.
3. Confirm deletions explicitly.
4. Add missing context in one message.

## Guardrail

Wrong memory compounds: every future brief inherits it.

## Done when

Memory that matches your current life.

## Copy-ready starter

```text
Help me with: memory correction routine. Inputs: Memory list, corrections, deletions. Ask me before spending, sending, or booking anything. Report back with: memory that matches your current life.
```

## Worked example

Illustrative scenario (invented details): teaching an agent how you like briefs written, so the tenth request needs no re-explanation. The job: Periodically review and correct what Poke remembers about preferences, people, and projects.

- **Input — Memory list:** the current list of 14 items, frozen at the start of the run.
- **Input — Corrections:** the current, dated version from Kite Logistics, not last month's copy.
- **Input — Deletions:** the narrow version covering Sam Okafor's items only, widened later if it works.

Run: Poke works the method in order — ask for the full memory list monthly; then correct facts, delete stale ones; then confirm deletions explicitly. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): memory that matches your current life. In this scenario that arrives as an export file plus a list of topics deliberately excluded from memory, dated and checkable against the source in under a minute.

Boundary in play: wrong memory compounds: every future brief inherits it. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Correct facts, delete stale ones" goes wrong in that the destructive step catches items outside the intended set because the selection rule matched more than expected. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of memory correction routine.
- **Failure:** Memory is assumed complete, so the agent fills gaps with plausible invention. **Recovery:** require the agent to flag what it does not know instead of completing the pattern; in memory correction routine specifically, compare the result with the evidence expected (memory that matches your current life) and treat any mismatch as this failure.
- **Failure:** There is no export, so leaving the service means losing everything it learned. **Recovery:** export memory/notes on a schedule and keep the copy somewhere you control; in memory correction routine specifically, compare the result with the evidence expected (memory that matches your current life) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: memory that matches your current life.
- [ ] Inputs actually used were the ones named (Memory list; corrections; deletions) — nothing extra was pulled in.
- [ ] Check that an excluded topic really is absent by asking about it directly (for memory correction routine, against memory list).
- [ ] Ask the agent to state what it believes about the topic and compare it with reality (for memory correction routine, against memory list).
- [ ] Boundary held: wrong memory compounds: every future brief inherits it.
- [ ] Uncertain, skipped or guessed items in memory correction routine are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Corrections replace, not accumulate: an old wrong fact left beside the new one will resurface — in memory correction routine this protects memory that matches your current life.
- Notes about other people stay minimal and factual; they are your working memory, not a dossier to share.
- Decide in advance which topics are never stored — health, money, family, credentials — and enforce the exclusion list.
- Skill-specific boundary for memory correction routine: wrong memory compounds: every future brief inherits it.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents proactive updates based on connected services and memory; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: long-term direction after the Cognition acquisition is NOT VERIFIED, and messaging-channel availability depends on platform rules and country. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

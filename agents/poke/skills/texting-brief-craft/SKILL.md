---
name: texting-brief-craft
description: "Texting Brief Craft skill."
---

# Poke — Texting Brief Craft

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Compress a delegation into one phone-readable message Poke can act on without a follow-up round.

## When to use it

Use this skill when: compress a delegation into one phone-readable message Poke can act on without a follow-up round.

## Inputs to give Poke

Goal, deadline with timezone, budget ceiling, approval point

## Method

1. Lead with the outcome verb, not background.
2. Put deadline and timezone in the same line.
3. Name the one decision Poke must not make alone.
4. End with the evidence you want back.

## Guardrail

Never bury a spending limit mid-paragraph; limits go on their own line.

## Done when

One message under roughly 90 words that needs no clarification.

## Copy-ready starter

```text
Help me with: texting brief craft. Inputs: Goal, deadline with timezone, budget ceiling, approval point. Ask me before spending, sending, or booking anything. Report back with: one message under roughly 90 words that needs no clarification.
```

## Worked example

Illustrative scenario (invented details): a thread where a contractor has gone quiet for four days and a decision is blocking two other people. The job: Compress a delegation into one phone-readable message Poke can act on without a follow-up round.

- **Input — Goal:** the outcome stated in one sentence at the top of the brief.
- **Input — Deadline with timezone:** Friday 17:00 Europe/London, hard cutoff.
- **Input — Budget ceiling:** $300 for the month across plan, credits, top-ups and purchases.
- **Input — Approval point:** explicit yes on the exact item and amount; silence does not count.

Run: Poke works the method in order — lead with the outcome verb, not background; then put deadline and timezone in the same line; then name the one decision Poke must not make alone. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): one message under roughly 90 words that needs no clarification. In this scenario that arrives as a numbered set of drafts, each labelled with recipient and intended send time, dated and checkable against the source in under a minute.

Boundary in play: never bury a spending limit mid-paragraph; limits go on their own line. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Context from one thread leaks into a message to a different person. **Recovery:** name the recipient and the source thread in the brief, and read the draft as if you were the recipient before approving; in texting brief craft specifically, compare the result with the evidence expected (one message under roughly 90 words that needs no clarification) and treat any mismatch as this failure.
- **Failure:** A sensitive topic is raised in a channel where the wrong audience can see it. **Recovery:** check the audience of the channel before drafting, and move the topic to a private channel if anyone unintended is present; in texting brief craft specifically, compare the result with the evidence expected (one message under roughly 90 words that needs no clarification) and treat any mismatch as this failure.
- **Failure:** A chase escalates too fast and damages a relationship that a slower cadence would have kept. **Recovery:** set the cadence and the escalation ceiling in advance, and stop the sequence the moment a reply arrives; for texting brief craft, re-check goal against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: one message under roughly 90 words that needs no clarification.
- [ ] Inputs actually used were the ones named (Goal; deadline with timezone; budget ceiling) — nothing extra was pulled in.
- [ ] Check that no other thread received a copy, forward or summary of this exchange (for texting brief craft, against goal).
- [ ] Confirm the send actually happened (or deliberately did not) in the thread itself, not from a summary (for texting brief craft, against goal).
- [ ] Boundary held: never bury a spending limit mid-paragraph; limits go on their own line.
- [ ] Uncertain, skipped or guessed items in texting brief craft are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval — in texting brief craft this protects one message under roughly 90 words that needs no clarification.
- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there.
- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised.
- Skill-specific boundary for texting brief craft: never bury a spending limit mid-paragraph; limits go on their own line.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents messaging-native delegation with inbox/calendar watching and proactive messages; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: money ceilings — plan price, credits, top-ups and purchases count toward one monthly ceiling you set. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

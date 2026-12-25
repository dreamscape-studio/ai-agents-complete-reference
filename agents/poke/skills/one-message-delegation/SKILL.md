---
name: one-message-delegation
description: "One Message Delegation skill."
---

# Poke — One-Message Delegation

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Hand over a complete small task in a single text instead of a drip-feed of corrections.

## When to use it

Use this skill when: hand over a complete small task in a single text instead of a drip-feed of corrections.

## Inputs to give Poke

Task, constraints, fallback if first option fails

## Method

1. State goal and window.
2. Give the fallback explicitly: stop, or try named alternative.
3. Ask for confirmation details, not a narrative.
4. Set a report-back time.

## Guardrail

If the task needs more than three constraints, split it; one message is not a contract.

## Done when

A delegated task with a defined stop condition.

## Copy-ready starter

```text
Help me with: one-message delegation. Inputs: Task, constraints, fallback if first option fails. Ask me before spending, sending, or booking anything. Report back with: a delegated task with a defined stop condition.
```

## Worked example

Illustrative scenario (invented details): a group chat that needs one clear decision from five busy people before Friday. The job: Hand over a complete small task in a single text instead of a drip-feed of corrections.

- **Input — Task:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Constraints:** as written in the brief, with anything missing flagged rather than assumed (for constraints specifically, re-checked at run time).
- **Input — Fallback if first option fails:** stop and report with the two closest options instead of improvising.

Run: Poke works the method in order — state goal and window; then give the fallback explicitly: stop, or try named alternative; then ask for confirmation details, not a narrative. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a delegated task with a defined stop condition. In this scenario that arrives as the exact draft text plus who it goes to and what decision it asks for, dated and checkable against the source in under a minute.

Boundary in play: if the task needs more than three constraints, split it; one message is not a contract. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** A chase escalates too fast and damages a relationship that a slower cadence would have kept. **Recovery:** set the cadence and the escalation ceiling in advance, and stop the sequence the moment a reply arrives; here that means pausing one-message delegation and confirming task with the owner before continuing.
- **Failure:** A draft is sent in your name with a commitment, date or tone you never approved. **Recovery:** keep drafts unsent by default; approval must cover the exact final wording, not an earlier version of it; for one-message delegation, re-check task against the source before re-running.
- **Failure:** A sensitive topic is raised in a channel where the wrong audience can see it. **Recovery:** check the audience of the channel before drafting, and move the topic to a private channel if anyone unintended is present; here that means pausing one-message delegation and confirming task with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: a delegated task with a defined stop condition.
- [ ] Inputs actually used were the ones named (Task; constraints; fallback if first option fails) — nothing extra was pulled in.
- [ ] Check that no other thread received a copy, forward or summary of this exchange (for one-message delegation, against task).
- [ ] Confirm the send actually happened (or deliberately did not) in the thread itself, not from a summary (for one-message delegation, against task).
- [ ] Boundary held: if the task needs more than three constraints, split it; one message is not a contract.
- [ ] Uncertain, skipped or guessed items in one-message delegation are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval — in one-message delegation this protects a delegated task with a defined stop condition.
- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised.
- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there.
- Skill-specific boundary for one-message delegation: if the task needs more than three constraints, split it; one message is not a contract.

## Capability grounding and NOT VERIFIED

This skill relies on messaging-native delegation with inbox/calendar watching and proactive messages, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: long-term direction after the Cognition acquisition is NOT VERIFIED, and messaging-channel availability depends on platform rules and country. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

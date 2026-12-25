---
name: escalation-phrasing
description: "Escalation Phrasing skill."
---

# Poke — Escalation Phrasing

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Phrase urgency so Poke escalates the right things immediately and batches the rest.

## When to use it

Use this skill when: phrase urgency so Poke escalates the right things immediately and batches the rest.

## Inputs to give Poke

Urgency levels you define, response times

## Method

1. Define P1/P2/P3 in your own words once.
2. Attach an example to each level.
3. State what Poke should do while waiting for you.
4. Review misclassified alerts monthly.

## Guardrail

Calling everything urgent trains you to ignore all of it.

## Done when

Alerts sorted by consequence, not by arrival.

## Copy-ready starter

```text
Help me with: escalation phrasing. Inputs: Urgency levels you define, response times. Ask me before spending, sending, or booking anything. Report back with: alerts sorted by consequence, not by arrival.
```

## Worked example

Illustrative scenario (invented details): a group chat that needs one clear decision from five busy people before Friday. The job: Phrase urgency so Poke escalates the right things immediately and batches the rest.

- **Input — Urgency levels you define:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Response times:** the narrow version covering Jonas Weber's items only, widened later if it works.

Run: Poke works the method in order — define P1/P2/P3 in your own words once; then attach an example to each level; then state what Poke should do while waiting for you. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): alerts sorted by consequence, not by arrival. In this scenario that arrives as a numbered set of drafts, each labelled with recipient and intended send time, dated and checkable against the source in under a minute.

Boundary in play: calling everything urgent trains you to ignore all of it. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Review misclassified alerts monthly" goes wrong in that the ranking step buries the one item that mattered because its signal was phrased differently from the rest. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of escalation phrasing.
- **Failure:** A sensitive topic is raised in a channel where the wrong audience can see it. **Recovery:** check the audience of the channel before drafting, and move the topic to a private channel if anyone unintended is present; here that means pausing escalation phrasing and confirming urgency levels you define with the owner before continuing.
- **Failure:** A chase escalates too fast and damages a relationship that a slower cadence would have kept. **Recovery:** set the cadence and the escalation ceiling in advance, and stop the sequence the moment a reply arrives; here that means pausing escalation phrasing and confirming urgency levels you define with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: alerts sorted by consequence, not by arrival.
- [ ] Inputs actually used were the ones named (Urgency levels you define; response times) — nothing extra was pulled in.
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for escalation phrasing, against urgency levels you define).
- [ ] Check that no other thread received a copy, forward or summary of this exchange (for escalation phrasing, against urgency levels you define).
- [ ] Boundary held: calling everything urgent trains you to ignore all of it.
- [ ] Uncertain, skipped or guessed items in escalation phrasing are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there — in escalation phrasing this protects alerts sorted by consequence, not by arrival.
- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised.
- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval.
- Skill-specific boundary for escalation phrasing: calling everything urgent trains you to ignore all of it.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents messaging-native delegation with inbox/calendar watching and proactive messages; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

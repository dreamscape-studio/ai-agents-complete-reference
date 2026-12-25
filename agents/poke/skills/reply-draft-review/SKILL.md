---
name: reply-draft-review
description: "Reply Draft Review skill."
---

# Poke — Reply Draft Review

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Get reply drafts in your voice while keeping the send button yours.

## When to use it

Use this skill when: get reply drafts in your voice while keeping the send button yours.

## Inputs to give Poke

Original mail, points to make, tone, lines not to cross

## Method

1. Give bullet points, not a script.
2. Ask for two tones only when stakes justify it.
3. Edit the draft yourself before sending.
4. Feed corrections back as standing style notes.

## Guardrail

Never let a draft invent commitments, dates, or prices you did not state.

## Done when

Drafts that sound like you on a good day.

## Copy-ready starter

```text
Help me with: reply draft review. Inputs: Original mail, points to make, tone, lines not to cross. Ask me before spending, sending, or booking anything. Report back with: drafts that sound like you on a good day.
```

## Worked example

Illustrative scenario (invented details): a group chat that needs one clear decision from five busy people before Friday. The job: Get reply drafts in your voice while keeping the send button yours.

- **Input — Original mail:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Points to make, tone:** short bullet list, plain language, no jargon, decisions first.
- **Input — Lines not to cross:** the narrow version covering Omar Haddad's items only, widened later if it works.

Run: Poke works the method in order — give bullet points, not a script; then ask for two tones only when stakes justify it; then edit the draft yourself before sending. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): drafts that sound like you on a good day. In this scenario that arrives as the exact draft text plus who it goes to and what decision it asks for, dated and checkable against the source in under a minute.

Boundary in play: never let a draft invent commitments, dates, or prices you did not state. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Edit the draft yourself before sending" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of reply draft review.
- **Failure:** Context from one thread leaks into a message to a different person. **Recovery:** name the recipient and the source thread in the brief, and read the draft as if you were the recipient before approving; for reply draft review, re-check original mail against the source before re-running.
- **Failure:** A sensitive topic is raised in a channel where the wrong audience can see it. **Recovery:** check the audience of the channel before drafting, and move the topic to a private channel if anyone unintended is present; in reply draft review specifically, compare the result with the evidence expected (drafts that sound like you on a good day) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: drafts that sound like you on a good day.
- [ ] Inputs actually used were the ones named (Original mail; points to make, tone; lines not to cross) — nothing extra was pulled in.
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for reply draft review, against original mail).
- [ ] Confirm the send actually happened (or deliberately did not) in the thread itself, not from a summary (for reply draft review, against original mail).
- [ ] Boundary held: never let a draft invent commitments, dates, or prices you did not state.
- [ ] Uncertain, skipped or guessed items in reply draft review are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there — in reply draft review this protects drafts that sound like you on a good day.
- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised.
- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval.
- Skill-specific boundary for reply draft review: never let a draft invent commitments, dates, or prices you did not state.

## Capability grounding and NOT VERIFIED

Documented basis: messaging-native delegation with inbox/calendar watching and proactive messages (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: long-term direction after the Cognition acquisition is NOT VERIFIED, and messaging-channel availability depends on platform rules and country. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

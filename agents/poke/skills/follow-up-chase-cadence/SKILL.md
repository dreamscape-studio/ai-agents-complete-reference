---
name: follow-up-chase-cadence
description: "Follow Up Chase Cadence skill."
---

# Poke — Follow-Up Chase Cadence

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Chase unanswered mail on a polite schedule with a hard stop, drafts shown before sending.

## When to use it

Use this skill when: chase unanswered mail on a polite schedule with a hard stop, drafts shown before sending.

## Inputs to give Poke

Who, about what, chase intervals, stop condition

## Method

1. Set first and second chase dates.
2. Cap total chases at two or three.
3. Show every draft before it sends.
4. Stop instantly on any reply, even a refusal.

## Guardrail

Chasing a person who already answered is the fastest way to look careless.

## Done when

Follow-ups that persist without pestering.

## Copy-ready starter

```text
Help me with: follow-up chase cadence. Inputs: Who, about what, chase intervals, stop condition. Ask me before spending, sending, or booking anything. Report back with: follow-ups that persist without pestering.
```

## Worked example

Illustrative scenario (invented details): a group chat that needs one clear decision from five busy people before Friday. The job: Chase unanswered mail on a polite schedule with a hard stop, drafts shown before sending.

- **Input — Who:** the current, dated version from Helios Labs, not last month's copy.
- **Input — About what:** the current, dated version from Northwind Studio, not last month's copy.
- **Input — Chase intervals:** the narrow version covering Lena Fischer's items only, widened later if it works.
- **Input — Stop condition:** as written in the brief, with anything missing flagged rather than assumed.

Run: Poke works the method in order — set first and second chase dates; then cap total chases at two or three; then show every draft before it sends. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): follow-ups that persist without pestering. In this scenario that arrives as the exact draft text plus who it goes to and what decision it asks for, dated and checkable against the source in under a minute.

Boundary in play: chasing a person who already answered is the fastest way to look careless. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Set first and second chase dates" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of follow-up chase cadence.
- **Failure:** A draft is sent in your name with a commitment, date or tone you never approved. **Recovery:** keep drafts unsent by default; approval must cover the exact final wording, not an earlier version of it; in follow-up chase cadence specifically, compare the result with the evidence expected (follow-ups that persist without pestering) and treat any mismatch as this failure.
- **Failure:** Context from one thread leaks into a message to a different person. **Recovery:** name the recipient and the source thread in the brief, and read the draft as if you were the recipient before approving; in follow-up chase cadence specifically, compare the result with the evidence expected (follow-ups that persist without pestering) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: follow-ups that persist without pestering.
- [ ] Inputs actually used were the ones named (Who; about what; chase intervals) — nothing extra was pulled in.
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for follow-up chase cadence, against who).
- [ ] Confirm the send actually happened (or deliberately did not) in the thread itself, not from a summary (for follow-up chase cadence, against who).
- [ ] Boundary held: chasing a person who already answered is the fastest way to look careless.
- [ ] Uncertain, skipped or guessed items in follow-up chase cadence are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there — in follow-up chase cadence this protects follow-ups that persist without pestering.
- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval.
- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised.
- Skill-specific boundary for follow-up chase cadence: chasing a person who already answered is the fastest way to look careless.

## Capability grounding and NOT VERIFIED

This skill relies on email and calendar management across Google and Microsoft accounts, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

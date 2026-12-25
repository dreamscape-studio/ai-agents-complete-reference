---
name: proactive-noise-audit
description: "Proactive Noise Audit skill."
---

# Poke — Proactive Noise Audit

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Monthly audit: which proactive messages earned their interruption, which get cut.

## When to use it

Use this skill when: monthly audit: which proactive messages earned their interruption, which get cut.

## Inputs to give Poke

Last month of proactive messages, your reactions

## Method

1. Count messages by Recipe.
2. Mark acted-on vs ignored.
3. Cut or batch the ignored.
4. Keep a noise budget: max alerts per day.

## Guardrail

If you ignore a Recipe three times, it is misdesigned, not unlucky.

## Done when

Signal density that stays high.

## Copy-ready starter

```text
Help me with: proactive noise audit. Inputs: Last month of proactive messages, your reactions. Ask me before spending, sending, or booking anything. Report back with: signal density that stays high.
```

## Worked example

Illustrative scenario (invented details): a thread where a contractor has gone quiet for four days and a decision is blocking two other people. The job: Monthly audit: which proactive messages earned their interruption, which get cut.

- **Input — Last month of proactive messages:** the current, dated version from Fernwood Clinic, not last month's copy.
- **Input — Your reactions:** alert only, no draft or booking, until the first week proves precision.

Run: Poke works the method in order — count messages by Recipe; then mark acted-on vs ignored; then cut or batch the ignored. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): signal density that stays high. In this scenario that arrives as the exact draft text plus who it goes to and what decision it asks for, dated and checkable against the source in under a minute.

Boundary in play: if you ignore a Recipe three times, it is misdesigned, not unlucky. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** A draft is sent in your name with a commitment, date or tone you never approved. **Recovery:** keep drafts unsent by default; approval must cover the exact final wording, not an earlier version of it; for proactive noise audit, re-check last month of proactive messages against the source before re-running.
- **Failure:** A sensitive topic is raised in a channel where the wrong audience can see it. **Recovery:** check the audience of the channel before drafting, and move the topic to a private channel if anyone unintended is present; for proactive noise audit, re-check last month of proactive messages against the source before re-running.
- **Failure:** Context from one thread leaks into a message to a different person. **Recovery:** name the recipient and the source thread in the brief, and read the draft as if you were the recipient before approving; here that means pausing proactive noise audit and confirming last month of proactive messages with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: signal density that stays high.
- [ ] Inputs actually used were the ones named (Last month of proactive messages; your reactions) — nothing extra was pulled in.
- [ ] Confirm the send actually happened (or deliberately did not) in the thread itself, not from a summary (for proactive noise audit, against last month of proactive messages).
- [ ] Check that no other thread received a copy, forward or summary of this exchange (for proactive noise audit, against last month of proactive messages).
- [ ] Boundary held: if you ignore a Recipe three times, it is misdesigned, not unlucky.
- [ ] Uncertain, skipped or guessed items in proactive noise audit are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval — in proactive noise audit this protects signal density that stays high.
- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there.
- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised.
- Skill-specific boundary for proactive noise audit: if you ignore a Recipe three times, it is misdesigned, not unlucky.

## Capability grounding and NOT VERIFIED

Documented basis: reminders and scheduled/background automations (Recipes) (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

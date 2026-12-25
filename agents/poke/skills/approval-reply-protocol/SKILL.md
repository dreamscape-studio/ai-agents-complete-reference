---
name: approval-reply-protocol
description: "Approval Reply Protocol skill."
---

# Poke — Approval Reply Protocol

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Use unambiguous yes/no replies so a thumbs-up in a busy thread is never read as spending approval.

## When to use it

Use this skill when: use unambiguous yes/no replies so a thumbs-up in a busy thread is never read as spending approval.

## Inputs to give Poke

Pending proposal with total cost and terms

## Method

1. Ask Poke to number each pending decision.
2. Reply with the number plus APPROVE or DECLINE.
3. Restate the ceiling you approved.
4. Require a confirmation message after execution.

## Guardrail

Emoji-only approval is banned for money, sends, and bookings.

## Done when

An auditable approval trail inside the chat.

## Copy-ready starter

```text
Help me with: approval reply protocol. Inputs: Pending proposal with total cost and terms. Ask me before spending, sending, or booking anything. Report back with: an auditable approval trail inside the chat.
```

## Worked example

Illustrative scenario (invented details): a thread where a contractor has gone quiet for four days and a decision is blocking two other people. The job: Use unambiguous yes/no replies so a thumbs-up in a busy thread is never read as spending approval.

- **Input — Pending proposal with total cost and terms:** $300 for the month, with $86 already used.

Run: Poke works the method in order — ask Poke to number each pending decision; then reply with the number plus APPROVE or DECLINE; then restate the ceiling you approved. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): an auditable approval trail inside the chat. In this scenario that arrives as a numbered set of drafts, each labelled with recipient and intended send time, dated and checkable against the source in under a minute.

Boundary in play: emoji-only approval is banned for money, sends, and bookings. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Reply with the number plus APPROVE or DECLINE" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of approval reply protocol.
- **Failure:** Context from one thread leaks into a message to a different person. **Recovery:** name the recipient and the source thread in the brief, and read the draft as if you were the recipient before approving; here that means pausing approval reply protocol and confirming pending proposal with total cost and terms with the owner before continuing.
- **Failure:** A sensitive topic is raised in a channel where the wrong audience can see it. **Recovery:** check the audience of the channel before drafting, and move the topic to a private channel if anyone unintended is present; in approval reply protocol specifically, compare the result with the evidence expected (an auditable approval trail inside the chat) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: an auditable approval trail inside the chat.
- [ ] Inputs actually used were the ones named (Pending proposal with total cost and terms) — nothing extra was pulled in.
- [ ] Check that no other thread received a copy, forward or summary of this exchange (for approval reply protocol, against pending proposal with total cost and terms).
- [ ] Read the exact final draft once as the recipient: recipient, commitment, date and tone all as intended (for approval reply protocol, against pending proposal with total cost and terms).
- [ ] Boundary held: emoji-only approval is banned for money, sends, and bookings.
- [ ] Uncertain, skipped or guessed items in approval reply protocol are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private details from other threads, health or money context, and third-party personal data stay out of drafts unless you put them there — in approval reply protocol this protects an auditable approval trail inside the chat.
- Chasing stops at the ceiling you set — frequency, tone and final step are decided before the first message, not improvised.
- Nothing is sent in your name without your explicit yes on the exact text; silence or an emoji is not approval.
- Skill-specific boundary for approval reply protocol: emoji-only approval is banned for money, sends, and bookings.

## Capability grounding and NOT VERIFIED

This skill relies on email and calendar management across Google and Microsoft accounts, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: money ceilings — plan price, credits, top-ups and purchases count toward one monthly ceiling you set.

NOT VERIFIED: long-term direction after the Cognition acquisition is NOT VERIFIED, and messaging-channel availability depends on platform rules and country. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

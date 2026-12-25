---
name: short-answer-requests
description: "Short Answer Requests skill."
---

# Poke — Short Answer Requests

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Ask for phone-scannable answers: decision first, evidence second, detail only on request.

## When to use it

Use this skill when: ask for phone-scannable answers: decision first, evidence second, detail only on request.

## Inputs to give Poke

Question, format wanted, maximum length

## Method

1. Specify 'answer in 3 lines or fewer'.
2. Ask for the deciding fact, not background.
3. Request links separately from conclusions.
4. Say when a longer brief is actually wanted.

## Guardrail

Short must not mean unsourced; numbers still need a source or NOT VERIFIED.

## Done when

Answers you can act on from a lock screen.

## Copy-ready starter

```text
Help me with: short answer requests. Inputs: Question, format wanted, maximum length. Ask me before spending, sending, or booking anything. Report back with: answers you can act on from a lock screen.
```

## Worked example

Illustrative scenario (invented details): three background automations competing for the same allowance in a busy week. The job: Ask for phone-scannable answers: decision first, evidence second, detail only on request.

- **Input — Question:** the three questions listed in the brief, answered with quoted sources.
- **Input — Format wanted:** short bullet list, plain language, no jargon, decisions first.
- **Input — Maximum length:** as written in the brief, with anything missing flagged rather than assumed.

Run: Poke works the method in order — specify 'answer in 3 lines or fewer'; then ask for the deciding fact, not background; then request links separately from conclusions. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): answers you can act on from a lock screen. In this scenario that arrives as a firing log for the first week: trigger, item, action taken, true or false positive, dated and checkable against the source in under a minute.

Boundary in play: short must not mean unsourced; numbers still need a source or NOT VERIFIED. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Allowance or credits are consumed by background work, leaving nothing for interactive tasks. **Recovery:** budget background work separately and review consumption weekly against the cap; in short answer requests specifically, compare the result with the evidence expected (answers you can act on from a lock screen) and treat any mismatch as this failure.
- **Failure:** An automation keeps running through holidays, travel or a changed situation because nobody paused it. **Recovery:** set pause dates and a resume checklist when the automation is created, not when it misfires; here that means pausing short answer requests and confirming question with the owner before continuing.
- **Failure:** Two automations act on the same item and duplicate messages, entries or chases. **Recovery:** give each automation one canonical job and a suppression rule for items already handled; here that means pausing short answer requests and confirming question with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: answers you can act on from a lock screen.
- [ ] Inputs actually used were the ones named (Question; format wanted; maximum length) — nothing extra was pulled in.
- [ ] Confirm the pause/resume control works by testing it once before you need it (for short answer requests, against question).
- [ ] Check consumption (credits, allowance, messages sent) against the budget you set (for short answer requests, against question).
- [ ] Boundary held: short must not mean unsourced; numbers still need a source or NOT VERIFIED.
- [ ] Uncertain, skipped or guessed items in short answer requests are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Automations that send, spend or book carry the same approval gates as interactive work — background does not mean unsupervised — in short answer requests this protects answers you can act on from a lock screen.
- Every automation has a named owner, a pause method and a review date; orphaned automations get switched off.
- Trigger scope is the narrowest that catches the real event; broad watches over private accounts need explicit justification.
- Skill-specific boundary for short answer requests: short must not mean unsourced; numbers still need a source or NOT VERIFIED.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents messaging-native delegation with inbox/calendar watching and proactive messages; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: free/Pro allowances are not published as exact numeric quotas, and after the allowance Poke continues in a lighter/slower mode. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

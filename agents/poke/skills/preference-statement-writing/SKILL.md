---
name: preference-statement-writing
description: "Preference Statement Writing skill."
---

# Poke — Preference Statement Writing

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Write preferences as testable rules Poke can apply, not vague tastes.

## When to use it

Use this skill when: write preferences as testable rules Poke can apply, not vague tastes.

## Inputs to give Poke

Preference, exceptions, strength (always/usually/never)

## Method

1. Use always/usually/never deliberately.
2. Add the exception that proves the rule.
3. Give one example per preference.
4. Revisit after it misfires once.

## Guardrail

Vague preferences produce confident wrong choices.

## Done when

Preferences applied the way you meant.

## Copy-ready starter

```text
Help me with: preference statement writing. Inputs: Preference, exceptions, strength (always/usually/never). Ask me before spending, sending, or booking anything. Report back with: preferences applied the way you meant.
```

## Worked example

Illustrative scenario (invented details): correcting a wrong 'fact' the agent has been confidently reusing for weeks. The job: Write preferences as testable rules Poke can apply, not vague tastes.

- **Input — Preference:** the current, dated version from Kite Logistics, not last month's copy.
- **Input — Exceptions:** Friday evening only; every other evening keeps the window.
- **Input — Strength (always/usually/never):** as written in the brief, with anything missing flagged rather than assumed.

Run: Poke works the method in order — use always/usually/never deliberately; then add the exception that proves the rule; then give one example per preference. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): preferences applied the way you meant. In this scenario that arrives as a statement of what is now believed/stored, with the correction replacing the old fact, dated and checkable against the source in under a minute.

Boundary in play: vague preferences produce confident wrong choices. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Sensitive context about other people is stored or resurfaced in the wrong conversation. **Recovery:** keep people-notes factual and minimal, and exclude sensitive topics from memory entirely; here that means pausing preference statement writing and confirming preference with the owner before continuing.
- **Failure:** A wrong or outdated preference is stored and then applied everywhere, compounding the error. **Recovery:** correct at the source, ask what else was derived from it, and re-check the next few outputs; here that means pausing preference statement writing and confirming preference with the owner before continuing.
- **Failure:** There is no export, so leaving the service means losing everything it learned. **Recovery:** export memory/notes on a schedule and keep the copy somewhere you control; here that means pausing preference statement writing and confirming preference with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: preferences applied the way you meant.
- [ ] Inputs actually used were the ones named (Preference; exceptions; strength (always/usually/never)) — nothing extra was pulled in.
- [ ] Confirm an export exists, is recent, and opens correctly (for preference statement writing, against preference).
- [ ] Ask the agent to state what it believes about the topic and compare it with reality (for preference statement writing, against preference).
- [ ] Boundary held: vague preferences produce confident wrong choices.
- [ ] Uncertain, skipped or guessed items in preference statement writing are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Decide in advance which topics are never stored — health, money, family, credentials — and enforce the exclusion list — in preference statement writing this protects preferences applied the way you meant.
- Notes about other people stay minimal and factual; they are your working memory, not a dossier to share.
- Corrections replace, not accumulate: an old wrong fact left beside the new one will resurface.
- Skill-specific boundary for preference statement writing: vague preferences produce confident wrong choices.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents proactive updates based on connected services and memory; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: web browsing and purchase checkout are outside the documented boundary used here — prepare the decision with Poke and complete payment yourself. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

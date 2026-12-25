---
name: people-and-context-notes
description: "People And Context Notes skill."
---

# Poke — People and Context Notes

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Keep brief, respectful context notes on people so drafts and briefs land well.

## When to use it

Use this skill when: keep brief, respectful context notes on people so drafts and briefs land well.

## Inputs to give Poke

Person, role, current open topics, sensitivities

## Method

1. One line on role, one on open topics.
2. Note communication preferences only.
3. Update after significant exchanges.
4. Never store secrets about third parties.

## Guardrail

Context notes are for courtesy, not dossiers.

## Done when

Messages that remember what matters.

## Copy-ready starter

```text
Help me with: people and context notes. Inputs: Person, role, current open topics, sensitivities. Ask me before spending, sending, or booking anything. Report back with: messages that remember what matters.
```

## Worked example

Illustrative scenario (invented details): teaching an agent how you like briefs written, so the tenth request needs no re-explanation. The job: Keep brief, respectful context notes on people so drafts and briefs land well.

- **Input — Person:** Jonas Weber at Helios Labs, reached through the address/number already on file.
- **Input — Role:** the current, dated version from Northwind Studio, not last month's copy.
- **Input — Current open topics, sensitivities:** 'Helios Labs' plus the two named competitors, public sources only.

Run: Poke works the method in order — one line on role, one on open topics; then note communication preferences only; then update after significant exchanges. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): messages that remember what matters. In this scenario that arrives as a statement of what is now believed/stored, with the correction replacing the old fact, dated and checkable against the source in under a minute.

Boundary in play: context notes are for courtesy, not dossiers. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Sensitive context about other people is stored or resurfaced in the wrong conversation. **Recovery:** keep people-notes factual and minimal, and exclude sensitive topics from memory entirely; in people and context notes specifically, compare the result with the evidence expected (messages that remember what matters) and treat any mismatch as this failure.
- **Failure:** A wrong or outdated preference is stored and then applied everywhere, compounding the error. **Recovery:** correct at the source, ask what else was derived from it, and re-check the next few outputs; for people and context notes, re-check person against the source before re-running.
- **Failure:** There is no export, so leaving the service means losing everything it learned. **Recovery:** export memory/notes on a schedule and keep the copy somewhere you control; in people and context notes specifically, compare the result with the evidence expected (messages that remember what matters) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: messages that remember what matters.
- [ ] Inputs actually used were the ones named (Person; role; current open topics, sensitivities) — nothing extra was pulled in.
- [ ] Confirm an export exists, is recent, and opens correctly (for people and context notes, against person).
- [ ] Ask the agent to state what it believes about the topic and compare it with reality (for people and context notes, against person).
- [ ] Boundary held: context notes are for courtesy, not dossiers.
- [ ] Uncertain, skipped or guessed items in people and context notes are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Notes about other people stay minimal and factual; they are your working memory, not a dossier to share — in people and context notes this protects messages that remember what matters.
- Corrections replace, not accumulate: an old wrong fact left beside the new one will resurface.
- Decide in advance which topics are never stored — health, money, family, credentials — and enforce the exclusion list.
- Skill-specific boundary for people and context notes: context notes are for courtesy, not dossiers.

## Capability grounding and NOT VERIFIED

This skill relies on proactive updates based on connected services and memory, as documented in [Poke capabilities](../../capabilities.md). The governing rule from [Poke safety and privacy](../../safety-and-privacy.md) is: approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

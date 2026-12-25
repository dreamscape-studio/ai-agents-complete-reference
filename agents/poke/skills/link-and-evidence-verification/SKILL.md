---
name: link-and-evidence-verification
description: "Link And Evidence Verification skill."
---

# Poke — Link and Evidence Verification

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Verify any link, confirmation, or figure Poke returns against the source before acting.

## When to use it

Use this skill when: verify any link, confirmation, or figure Poke returns against the source before acting.

## Inputs to give Poke

Claim, source link, independent check route

## Method

1. Open the source yourself.
2. Match dates, totals, names digit by digit.
3. Treat unsourced figures as NOT VERIFIED.
4. Report mismatches and ask for correction.

## Guardrail

A confident summary is not evidence.

## Done when

Decisions grounded in checked facts.

## Copy-ready starter

```text
Help me with: link and evidence verification. Inputs: Claim, source link, independent check route. Ask me before spending, sending, or booking anything. Report back with: decisions grounded in checked facts.
```

## Worked example

Illustrative scenario (invented details): a weekly dashboard assembled from three systems that never quite agree with each other. The job: Verify any link, confirmation, or figure Poke returns against the source before acting.

- **Input — Claim:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Source link:** the narrow version covering Omar Haddad's items only, widened later if it works.
- **Input — Independent check route:** the narrow version covering Lena Fischer's items only, widened later if it works.

Run: Poke works the method in order — open the source yourself; then match dates, totals, names digit by digit; then treat unsourced figures as NOT VERIFIED. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): decisions grounded in checked facts. In this scenario that arrives as a run log: records read, created, skipped and queued, with reasons, dated and checkable against the source in under a minute.

Boundary in play: a confident summary is not evidence. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Match dates, totals, names digit by digit" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of link and evidence verification.
- **Failure:** A formula or mapping error propagates silently through every row of the output. **Recovery:** validate totals and a hand-checked sample before trusting the batch; a wrong rule is worse than a wrong row; here that means pausing link and evidence verification and confirming claim with the owner before continuing.
- **Failure:** Records are matched on a fuzzy key and two different entities merge into one. **Recovery:** match on stable identifiers, queue ambiguous matches, and never merge on name similarity alone; for link and evidence verification, re-check claim against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: decisions grounded in checked facts.
- [ ] Inputs actually used were the ones named (Claim; source link; independent check route) — nothing extra was pulled in.
- [ ] Confirm ambiguous or failed items are queued with reasons, not dropped (for link and evidence verification, against claim).
- [ ] Reconcile record counts and control totals between source and destination (for link and evidence verification, against claim).
- [ ] Boundary held: a confident summary is not evidence.
- [ ] Uncertain, skipped or guessed items in link and evidence verification are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- A second check (sample or double-entry) is built in for anything that feeds money, payroll or compliance — in link and evidence verification this protects decisions grounded in checked facts.
- Exports of personal or financial data are minimised, stored in their proper home, and never left in downloads folders.
- Record-changing steps pause for approval with the exact records and amounts shown; read-only pulls may proceed.
- Skill-specific boundary for link and evidence verification: a confident summary is not evidence.

## Capability grounding and NOT VERIFIED

Documented basis: messaging-native delegation with inbox/calendar watching and proactive messages (see [Poke capabilities](../../capabilities.md)), bounded by this rule in [Poke safety and privacy](../../safety-and-privacy.md): approval gates — spending, sending in your name, booking/cancelling and changing account settings require your explicit yes.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

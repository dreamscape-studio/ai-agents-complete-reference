---
name: confirmation-readback
description: "Confirmation Readback skill."
---

# Poke — Confirmation Readback

> Unofficial community reference, checked 2026-12-25. Not affiliated with Poke. Grounded in the documented boundary in [../../README.md](../../README.md): messaging-native, inbox/calendar watching, proactive messages and Recipes, human errands on Ultra. Poke does not browse the web or check out purchases in this boundary; prepare the decision with Poke and complete payment yourself. Anything unconfirmed is marked NOT VERIFIED.

Make Poke read back dates, totals, and recipients before anything irreversible happens.

## When to use it

Use this skill when: make Poke read back dates, totals, and recipients before anything irreversible happens.

## Inputs to give Poke

Proposed action, exact recipient, total cost

## Method

1. Ask for a readback line before execution.
2. Check timezone, not just clock time.
3. Correct one field at a time.
4. Only then approve by number.

## Guardrail

A readback you skim is theatre; check the total and the date digit by digit.

## Done when

Fewer wrong-day, wrong-person errors.

## Copy-ready starter

```text
Help me with: confirmation readback. Inputs: Proposed action, exact recipient, total cost. Ask me before spending, sending, or booking anything. Report back with: fewer wrong-day, wrong-person errors.
```

## Worked example

Illustrative scenario (invented details): a month-end pile-up where three supplier invoices, a card charge and a renewal all land in the same week. The job: Make Poke read back dates, totals, and recipients before anything irreversible happens.

- **Input — Proposed action:** alert only, no draft or booking, until the first week proves precision.
- **Input — Exact recipient:** Jonas Weber at Helios Labs, reached through the address/number already on file.
- **Input — Total cost:** a cap of $45, itemised afterwards.

Run: Poke works the method in order — ask for a readback line before execution; then check timezone, not just clock time; then correct one field at a time. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): fewer wrong-day, wrong-person errors. In this scenario that arrives as an itemised list with amounts, dates and the running total against the ceiling, dated and checkable against the source in under a minute.

Boundary in play: a readback you skim is theatre; check the total and the date digit by digit. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Ask for a readback line before execution" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of confirmation readback.
- **Failure:** A duplicate of an already-recorded charge is entered again under a slightly different description. **Recovery:** search by amount plus date before creating anything new; if a near-match exists, link to it and ask; here that means pausing confirmation readback and confirming proposed action with the owner before continuing.
- **Failure:** A price, credit balance or ceiling quoted earlier has changed by the time the action runs. **Recovery:** re-read the current figure at action time and re-approve if it moved beyond the agreed tolerance; for confirmation readback, re-check proposed action against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: fewer wrong-day, wrong-person errors.
- [ ] Inputs actually used were the ones named (Proposed action; exact recipient; total cost) — nothing extra was pulled in.
- [ ] Confirm no duplicate exists by searching the ledger/account for the same amount within seven days (for confirmation readback, against proposed action).
- [ ] Check the final balance or remaining credit against the ceiling you set, not against the agent's summary (for confirmation readback, against proposed action).
- [ ] Boundary held: a readback you skim is theatre; check the total and the date digit by digit.
- [ ] Uncertain, skipped or guessed items in confirmation readback are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step — in confirmation readback this protects fewer wrong-day, wrong-person errors.
- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount.
- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed.
- Skill-specific boundary for confirmation readback: a readback you skim is theatre; check the total and the date digit by digit.

## Capability grounding and NOT VERIFIED

Grounding: [Poke capabilities](../../capabilities.md) documents messaging-native delegation with inbox/calendar watching and proactive messages; [Poke safety and privacy](../../safety-and-privacy.md) sets this boundary: money ceilings — plan price, credits, top-ups and purchases count toward one monthly ceiling you set. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: Ultra human-task expenses and top-ups can add cost beyond the plan price; current terms need confirming in your account. Confirm the relevant entitlement, limit or behaviour in your own Poke account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

[Category index](../README.md) | [Poke overview](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

---
Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners.

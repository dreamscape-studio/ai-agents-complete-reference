---
name: caregiver-household-coordination
description: "Caregiver Household Coordination skill."
---

# Caregiver Household Coordination — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for coordinating care visits, reminders and family updates. Documented basis: caregiver fit documented. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

care recipient, visitors, medication reminders, appointments. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Separate shared logistics from private health detail** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Assign visit owners** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Confirm professional carer times** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Keep emergency contacts current** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

care logistics the family can see and trust. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Orbits does not replace professional care or medical advice. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, coordinate this week's care visits and appointments in Home, keeping health details private in You.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?

## Worked example

Illustrative run (values invented for this example). Omar asks Orbits (Bit) to handle coordinating care visits, reminders and family updates, supplying care recipient, visitors, medication reminders, appointments. Concretely that means the people involved by name, what each person may see/decide, dates around 2027-04-04, and the channel where agreement will be recorded. The agent works read-only/draft-only first and returns a coordination brief: who agreed what, by when, what is still open, and the exact message draft for anything sent to others. Mid-run, the step "Assign visit owners — do this in Orbits/Bit and confirm the result in the app before moving on" is where Omar checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with care logistics the family can see and trust, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **One person's tentative 'maybe' is recorded as a commitment and others plan around it.** Recovery: mark it tentative, reconfirm with that person directly, and update everyone who relied on it. Record the correction against this skill's inputs (care recipient, visitors, medication reminders, appointments) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of coordinating care visits, reminders and family updates, not the whole task, and compare against the first result.
- **Private context about one person leaks into a message to the group.** Recovery: send the corrected minimum to the group, tell the affected person what was shared, and tighten the template. Note it in the run log beside care logistics the family can see and trust, with the date it was caught.
- **Two coordinators (or two assistants) issue conflicting instructions to the same person.** Recovery: name one coordinator, cancel the duplicate instruction explicitly, and record the single agreed version. Then re-check the promised evidence (care logistics the family can see and trust) before closing the run.
- **Known limit bites: Orbits does not replace professional care or medical advice.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — care logistics the family can see and trust — checked against the source records, not the agent's summary.
- [ ] Each commitment names its owner and date and was confirmed by that person, not inferred.
- [ ] The sent message matches the approved draft word for word.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Share the minimum slice each person needs; one person's details are not briefing material for another (in this skill: care recipient, visitors, medication reminders, appointments).
- Messages to third parties in your name are approved as exact text before sending — applied here to coordinating care visits, reminders and family updates.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in coordinating care visits, reminders and family updates; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: Home membership with assigned owners, group-chat-to-task capture, and caregiver/babysitter coordination workflows (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

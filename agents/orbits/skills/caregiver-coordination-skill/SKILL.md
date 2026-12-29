---
name: caregiver-coordination-skill
description: "Skill: caregiver household coordination for Orbits — sharing the right slice with a caregiver, nothing more. Use when you need to perform repeatably as a named skill this work with an explicit approval gate and evidence."
---

# Skill: caregiver household coordination — Orbits

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Pricing and limits](../../pricing-and-limits.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original wording under the repository MIT licence; no vendor text is copied.

## When to use

Use this to perform repeatably as a named skill sharing the right slice with a caregiver, nothing more — with Orbits, working through the shared Home and private You spaces, Today screen and daily briefing, household email intelligence, lists, chores, records, and Bit by app chat, direct text, or family group chat. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- caregiver, tasks, sharing limits
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (sharing the right slice with a caregiver, nothing more), inputs (caregiver, tasks, sharing limits), surfaces allowed (the shared Home and private You spaces, Today screen and daily briefing, household email intelligence, lists, chores, records, and Bit by app chat, direct text, or family group chat), and the approval gate.
2. Start read-only or draft-only. Ask Bit to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (spending, booking, messaging outsiders, or changing another member's commitments). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (coordination brief with boundaries), record cost or usage, and write down what to do differently next run.

## Skill contract

- **Trigger:** you ask for sharing the right slice with a caregiver, nothing more, or the named schedule fires.
- **Never:** spending, booking, messaging outsiders, or changing another member's commitments without your explicit yes; never invent missing inputs.
- **Always:** return coordination brief with boundaries, name unknowns, and record corrections.

## Approval gate

Stop and ask for an explicit yes before spending, booking, messaging outsiders, or changing another member's commitments. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- coordination brief with boundaries
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- caregiver access needs consent review
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../../capabilities.md) are NOT VERIFIED.
- Pricing basis: the conflicting free-versus-membership signals; confirm price and period at checkout; confirm current terms in [pricing and limits](../../pricing-and-limits.md) before paying.

## Worked example

Illustrative run (values invented for this example). Lena asks Orbits (Bit) to handle sharing the right slice with a caregiver, nothing more, supplying caregiver, tasks, sharing limits. Concretely that means the people involved by name, what each person may see/decide, dates around 2027-05-20, and the channel where agreement will be recorded. The agent works read-only/draft-only first and returns a coordination brief: who agreed what, by when, what is still open, and the exact message draft for anything sent to others. Mid-run, the step "Start read-only or draft-only. Ask Bit to show its plan and the sources it will use before it changes anything" is where Lena checks the first small result against the source before anything proceeds. Run as the named skill, the same inputs and gate apply every time, so runs are comparable. The run closes with coordination brief with boundaries, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The named skill is invoked with missing inputs and fills the gaps by guessing.** Recovery: stop at the missing input, name it, and resume only when it is supplied — invented inputs invalidate the evidence. Then re-check the promised evidence (coordination brief with boundaries) before closing the run.
- **One person's tentative 'maybe' is recorded as a commitment and others plan around it.** Recovery: mark it tentative, reconfirm with that person directly, and update everyone who relied on it. Record the correction against this skill's inputs (caregiver, tasks, sharing limits) so the next run starts clean.
- **Private context about one person leaks into a message to the group.** Recovery: send the corrected minimum to the group, tell the affected person what was shared, and tighten the template. Re-run only the affected part of sharing the right slice with a caregiver, nothing more, not the whole task, and compare against the first result.
- **Two coordinators (or two assistants) issue conflicting instructions to the same person.** Recovery: name one coordinator, cancel the duplicate instruction explicitly, and record the single agreed version. Note it in the run log beside coordination brief with boundaries, with the date it was caught.
- **Known limit bites: Caregiver access needs consent review.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — coordination brief with boundaries — checked against the source records, not the agent's summary.
- [ ] Each commitment names its owner and date and was confirmed by that person, not inferred.
- [ ] The sent message matches the approved draft word for word.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Share the minimum slice each person needs; one person's details are not briefing material for another (in this skill: caregiver, tasks, sharing limits).
- Messages to third parties in your name are approved as exact text before sending — applied here to sharing the right slice with a caregiver, nothing more.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in sharing the right slice with a caregiver, nothing more; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: Home membership with assigned owners, group-chat-to-task capture, and caregiver/babysitter coordination workflows (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

## Related

- [Orbits overview](../../README.md)
- [Skills index](../README.md)
- [Capabilities](../../capabilities.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

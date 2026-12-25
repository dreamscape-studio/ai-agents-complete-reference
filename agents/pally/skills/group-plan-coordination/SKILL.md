---
name: pally-group-plan-coordination
description: Coordinate a group plan across messaging threads. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Group Plan Coordination

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Coordinate a group plan across messaging threads. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Collect constraints from each person once, in one place.
2. Propose two concrete options instead of an open question.
3. Name who decides if the group does not converge by a deadline.
4. Send the final plan with place, time and cost split in one message.

## Message to send

```text
Please handle this: Coordinate a group plan across messaging threads. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Pally has its own phone number and email address and can place outbound calls to businesses, documented as included in the free core. A call is still an action in your name: script it, bound it, and demand a report of who said what.

## Evidence of done

A final plan message everyone can quote back. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Endless option polling; convergence needs a decider and a deadline.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Priya asks Pally to handle coordinate a group plan across messaging threads, supplying the people involved by name, what each person may see/decide, dates around 2027-03-27, and the channel where agreement will be recorded. The agent works read-only/draft-only first and returns a coordination brief: who agreed what, by when, what is still open, and the exact message draft for anything sent to others. Mid-run, the step "Propose two concrete options instead of an open question" is where Priya checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with final plan message everyone can quote back, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **One person's tentative 'maybe' is recorded as a commitment and others plan around it.** Recovery: mark it tentative, reconfirm with that person directly, and update everyone who relied on it. Re-run only the affected part of coordinate a group plan across messaging threads, not the whole task, and compare against the first result.
- **Private context about one person leaks into a message to the group.** Recovery: send the corrected minimum to the group, tell the affected person what was shared, and tighten the template. Note it in the run log beside final plan message everyone can quote back, with the date it was caught.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Then re-check the promised evidence (final plan message everyone can quote back) before closing the run.
- **Two coordinators (or two assistants) issue conflicting instructions to the same person.** Recovery: name one coordinator, cancel the duplicate instruction explicitly, and record the single agreed version. Record the correction against this skill's inputs (the people involved by name, what each person may see/decide, dates around 2027-03-27, and the channel where agreement will be recorded) so the next run starts clean.
- **Known limit bites: Endless option polling; convergence needs a decider and a deadline.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — final plan message everyone can quote back — checked against the source records, not the agent's summary.
- [ ] Each commitment names its owner and date and was confirmed by that person, not inferred.
- [ ] The sent message matches the approved draft word for word.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Share the minimum slice each person needs; one person's details are not briefing material for another (in this skill: the people involved by name, what each person may see/decide, dates around 2027-03-27, and the channel where agreement will be recorded).
- Messages to third parties in your name are approved as exact text before sending — applied here to coordinate a group plan across messaging threads.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in coordinate a group plan across messaging threads; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: coordination with other users' Pally assistants (Trusted Pals) and group-plan coordination over messaging (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

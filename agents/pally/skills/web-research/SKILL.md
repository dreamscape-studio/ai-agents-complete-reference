---
name: pally-web-research
description: Delegate documented web research and get checkable answers. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Web Research with Sources

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Delegate documented web research and get checkable answers. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. State the question, the decision it feeds and the date freshness required.
2. Require a source link per claim that matters.
3. Ask what would change the recommendation.
4. Forbid booking or buying as part of research.

## Message to send

```text
Please handle this: Delegate documented web research and get checkable answers. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Pally has its own phone number and email address and can place outbound calls to businesses, documented as included in the free core. A call is still an action in your name: script it, bound it, and demand a report of who said what.

## Evidence of done

A short answer with linked sources and a stated uncertainty. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- A confident summary without links cannot be checked in under a minute; reject it.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Maya asks Pally to handle delegate documented web research and get checkable answers, supplying the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-05-11, and what would change your decision. The agent works read-only/draft-only first and returns an answer with each load-bearing claim tied to a named source and date, disagreements between sources shown, and unknowns marked NOT VERIFIED. Mid-run, the step "Require a source link per claim that matters" is where Maya checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with short answer with linked sources and a stated uncertainty, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Then re-check the promised evidence (short answer with linked sources and a stated uncertainty) before closing the run.
- **A confident claim rests on a marketing page or an old version of the documentation.** Recovery: re-check against the current official source, date-stamp the claim, and downgrade anything unconfirmed to NOT VERIFIED. Record the correction against this skill's inputs (the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-05-11, and what would change your decision) so the next run starts clean.
- **Sources disagree and the summary silently picks one side.** Recovery: present both positions with their sources and say what evidence would settle it. Re-run only the affected part of delegate documented web research and get checkable answers, not the whole task, and compare against the first result.
- **The research answers a nearby question instead of the one that drives your decision.** Recovery: restate the decision question, map each finding to it, and drop findings that do not bear on it. Note it in the run log beside short answer with linked sources and a stated uncertainty, with the date it was caught.
- **Known limit bites: A confident summary without links cannot be checked in under a minute; reject it.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — short answer with linked sources and a stated uncertainty — checked against the source records, not the agent's summary.
- [ ] Open two cited sources yourself; the claims attributed to them must actually be there.
- [ ] Every NOT VERIFIED item is listed in one place, not scattered or softened.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Research reads; it does not sign up, pay, message or grant access on the way to an answer (in this skill: the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-05-11, and what would change your decision).
- Personal data is not pasted into third-party tools to 'help' the research without your approval — applied here to delegate documented web research and get checkable answers.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in delegate documented web research and get checkable answers; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: web research returned into the messaging thread with sources you can open (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

---
name: pally-price-comparison
description: Compare prices across sellers before Pally buys anything. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Price Comparison before Any Purchase

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Compare prices across sellers before Pally buys anything. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Fix the exact item, quantity and delivery deadline first.
2. Compare total price including fees, taxes and delivery, not headline price.
3. Include the direct-from-seller price beside any agent-arranged price.
4. Ask whether any merchant fee is included in the agent price, since the funding model is NOT VERIFIED.

## Message to send

```text
Please handle this: Compare prices across sellers before Pally buys anything. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Persistent memory of people, plans and details is documented, and the privacy policy states data may train or evaluate Pally models unless you opt out, with Google data excluded from generalised training. Memory is a convenience and an exposure; audit both.

## Evidence of done

A total-cost table with the direct price shown for comparison. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Headline prices hide fees; the cheapest listing is often the most expensive checkout.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Lena asks Pally to handle compare prices across sellers before Pally buys anything, supplying the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-05-14, and what would change your decision. The agent works read-only/draft-only first and returns an answer with each load-bearing claim tied to a named source and date, disagreements between sources shown, and unknowns marked NOT VERIFIED. Mid-run, the step "Compare total price including fees, taxes and delivery, not headline price" is where Lena checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with total-cost table with the direct price shown for comparison, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Then re-check the promised evidence (total-cost table with the direct price shown for comparison) before closing the run.
- **A confident claim rests on a marketing page or an old version of the documentation.** Recovery: re-check against the current official source, date-stamp the claim, and downgrade anything unconfirmed to NOT VERIFIED. Record the correction against this skill's inputs (the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-05-14, and what would change your decision) so the next run starts clean.
- **Sources disagree and the summary silently picks one side.** Recovery: present both positions with their sources and say what evidence would settle it. Re-run only the affected part of compare prices across sellers before Pally buys anything, not the whole task, and compare against the first result.
- **The research answers a nearby question instead of the one that drives your decision.** Recovery: restate the decision question, map each finding to it, and drop findings that do not bear on it. Note it in the run log beside total-cost table with the direct price shown for comparison, with the date it was caught.
- **Known limit bites: Headline prices hide fees; the cheapest listing is often the most expensive checkout.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — total-cost table with the direct price shown for comparison — checked against the source records, not the agent's summary.
- [ ] Open two cited sources yourself; the claims attributed to them must actually be there.
- [ ] Every NOT VERIFIED item is listed in one place, not scattered or softened.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Research reads; it does not sign up, pay, message or grant access on the way to an answer (in this skill: the question in one sentence, sources allowed (official docs first), a date cutoff of 2027-05-14, and what would change your decision).
- Personal data is not pasted into third-party tools to 'help' the research without your approval — applied here to compare prices across sellers before Pally buys anything.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in compare prices across sellers before Pally buys anything; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: web research returned into the messaging thread with sources you can open (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

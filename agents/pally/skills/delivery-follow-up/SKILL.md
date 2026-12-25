---
name: pally-delivery-follow-up
description: Follow a delayed or missing delivery to a resolution. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Delivery and Order Follow-Up

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Follow a delayed or missing delivery to a resolution. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Record order number, promised date and carrier tracking state.
2. Ask Pally to check status on a cadence and report only changes.
3. Escalate to the seller, not just the carrier, when the promise is broken.
4. Decide in advance refund versus reship so the call has an answer ready.

## Message to send

```text
Please handle this: Follow a delayed or missing delivery to a resolution. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Persistent memory of people, plans and details is documented, and the privacy policy states data may train or evaluate Pally models unless you opt out, with Google data excluded from generalised training. Memory is a convenience and an exposure; audit both.

## Evidence of done

A delivered parcel or a refund, with a change-only status log. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Daily no-news updates that bury the one change that matters.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Karim asks Pally to handle follow a delayed or missing delivery to a resolution, supplying the source material named explicitly (documents, threads, data export dated 2027-04-25), the audience, and the decision the output must support. The agent works read-only/draft-only first and returns a structured draft/brief where every claim traces to a named source, open questions are listed separately, and anything sent or published waits for your approval. Mid-run, the step "Ask Pally to check status on a cadence and report only changes" is where Karim checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with delivered parcel or a refund, with a change-only status log, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A figure or quote is carried from an old version of the source after the source changed.** Recovery: re-pull from the current source, mark the changed lines, and note the version/date used. Record the correction against this skill's inputs (the source material named explicitly (documents, threads, data export dated 2027-04-25), the audience, and the decision the output must support) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of follow a delayed or missing delivery to a resolution, not the whole task, and compare against the first result.
- **The draft states a commitment (date, price, scope) that was only discussed, not agreed.** Recovery: downgrade it to 'proposed', cite who said what, and keep it out of anything external until agreed. Note it in the run log beside delivered parcel or a refund, with a change-only status log, with the date it was caught.
- **Feedback is applied to the wrong version, so corrections vanish in the next draft.** Recovery: work from one named current version, log each correction against it, and diff before sending. Then re-check the promised evidence (delivered parcel or a refund, with a change-only status log) before closing the run.
- **Known limit bites: Daily no-news updates that bury the one change that matters.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — delivered parcel or a refund, with a change-only status log — checked against the source records, not the agent's summary.
- [ ] Spot-check three claims against their sources; each must match exactly, including numbers and dates.
- [ ] Open questions and assumptions are listed, not buried in confident prose.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Customer/colleague personal data and confidential figures stay within the named audience; widening distribution is a separate approval (in this skill: the source material named explicitly (documents, threads, data export dated 2027-04-25), the audience, and the decision the output must support).
- Nothing is sent, published or filed externally from a draft you have not approved in its final form — applied here to follow a delayed or missing delivery to a resolution.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in follow a delayed or missing delivery to a resolution; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: digests and briefs from connected work tools (for example GitHub, Jira, Linear, Slack, Notion, Todoist, Drive/Sheets) delivered in-thread (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

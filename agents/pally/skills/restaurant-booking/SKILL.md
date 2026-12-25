---
name: pally-restaurant-booking
description: Delegate a restaurant reservation with a hard approval gate. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Restaurant Booking by Message

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Delegate a restaurant reservation with a hard approval gate. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Give date, party size, area, cuisine limits and budget per person.
2. Ask for two or three options with cancellation terms before booking.
3. Approve the exact venue and time in the thread.
4. Require the confirmation name or number as evidence.

## Message to send

```text
Please handle this: Delegate a restaurant reservation with a hard approval gate. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Connecting WhatsApp, iMessage, email, a read-only bank account and saved website logins is extensive exposure. Connect one account at a time, narrowest scope first, and keep a register with a revocation path for each.

## Evidence of done

A confirmation with venue, time, party size and cancellation terms. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Booking the first available table instead of an acceptable one; options first, always.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Tom asks Pally to handle delegate a restaurant reservation with a hard approval gate, supplying the source material named explicitly (documents, threads, data export dated 2027-06-03), the audience, and the decision the output must support. The agent works read-only/draft-only first and returns a structured draft/brief where every claim traces to a named source, open questions are listed separately, and anything sent or published waits for your approval. Mid-run, the step "Ask for two or three options with cancellation terms before booking" is where Tom checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with confirmation with venue, time, party size and cancellation terms, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A figure or quote is carried from an old version of the source after the source changed.** Recovery: re-pull from the current source, mark the changed lines, and note the version/date used. Note it in the run log beside confirmation with venue, time, party size and cancellation terms, with the date it was caught.
- **The draft states a commitment (date, price, scope) that was only discussed, not agreed.** Recovery: downgrade it to 'proposed', cite who said what, and keep it out of anything external until agreed. Then re-check the promised evidence (confirmation with venue, time, party size and cancellation terms) before closing the run.
- **Feedback is applied to the wrong version, so corrections vanish in the next draft.** Recovery: work from one named current version, log each correction against it, and diff before sending. Record the correction against this skill's inputs (the source material named explicitly (documents, threads, data export dated 2027-06-03), the audience, and the decision the output must support) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of delegate a restaurant reservation with a hard approval gate, not the whole task, and compare against the first result.
- **Known limit bites: Booking the first available table instead of an acceptable one; options first, always.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — confirmation with venue, time, party size and cancellation terms — checked against the source records, not the agent's summary.
- [ ] Spot-check three claims against their sources; each must match exactly, including numbers and dates.
- [ ] Open questions and assumptions are listed, not buried in confident prose.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Customer/colleague personal data and confidential figures stay within the named audience; widening distribution is a separate approval (in this skill: the source material named explicitly (documents, threads, data export dated 2027-06-03), the audience, and the decision the output must support).
- Nothing is sent, published or filed externally from a draft you have not approved in its final form — applied here to delegate a restaurant reservation with a hard approval gate.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in delegate a restaurant reservation with a hard approval gate; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: digests and briefs from connected work tools (for example GitHub, Jira, Linear, Slack, Notion, Todoist, Drive/Sheets) delivered in-thread (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

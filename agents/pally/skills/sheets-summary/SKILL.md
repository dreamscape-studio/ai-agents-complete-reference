---
name: pally-sheets-summary
description: Summarise a connected Sheet accurately. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Sheets Summary without Spreadsheet Roulette

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Summarise a connected Sheet accurately. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Name the sheet, tab and the question the numbers must answer.
2. Require totals to state which rows were included.
3. Ask for the cell range behind any figure.
4. Spot-check one figure yourself before acting on the summary.

## Message to send

```text
Please handle this: Summarise a connected Sheet accurately. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

How the free core is funded, including whether merchants pay fees on bookings or purchases, is NOT VERIFIED in the sources checked. Before approving any agent-made booking, compare the total against booking direct and ask what fees are included.

## Evidence of done

Figures with their ranges stated and one spot-check passed. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- A confident total over the wrong rows; ranges make numbers auditable.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Priya asks Pally to handle summarise a connected Sheet accurately, supplying the records/memory in scope, the date range ending 2027-05-17, and what must be kept, corrected or deleted. The agent works read-only/draft-only first and returns an inventory of what is held where, corrections/deletions applied item by item, and an export or log you can keep outside the agent. Mid-run, the step "Require totals to state which rows were included" is where Priya checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with figures with their ranges stated and one spot-check passed, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **Deleting in one place leaves copies in memory, exports or connected apps, so the data quietly persists.** Recovery: list every copy location first, delete per location, and verify by searching for the item afterwards. Re-run only the affected part of summarise a connected Sheet accurately, not the whole task, and compare against the first result.
- **A correction overwrites the old value with no record, so a later dispute cannot be reconstructed.** Recovery: keep a dated change log (old, new, reason) outside the agent's own memory. Note it in the run log beside figures with their ranges stated and one spot-check passed, with the date it was caught.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Then re-check the promised evidence (figures with their ranges stated and one spot-check passed) before closing the run.
- **An export is produced but is incomplete or unreadable outside the product.** Recovery: open the export yourself, check record counts against the inventory, and treat gaps as NOT VERIFIED. Record the correction against this skill's inputs (the records/memory in scope, the date range ending 2027-05-17, and what must be kept, corrected or deleted) so the next run starts clean.
- **Known limit bites: A confident total over the wrong rows; ranges make numbers auditable.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — figures with their ranges stated and one spot-check passed — checked against the source records, not the agent's summary.
- [ ] Record counts before/after reconcile, and a search for a deleted item returns nothing.
- [ ] The export opens outside the product and contains the fields the inventory promised.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Exports containing personal data are stored like credentials: named location, limited access, no public links (in this skill: the records/memory in scope, the date range ending 2027-05-17, and what must be kept, corrected or deleted).
- Deletion and sharing of records about other people need care: their data is not yours to publish — applied here to summarise a connected Sheet accurately.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in summarise a connected Sheet accurately; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: persistent memory of people, plans and preferences, with memory-hygiene and exit/export routes (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

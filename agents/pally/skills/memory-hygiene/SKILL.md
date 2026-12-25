---
name: pally-memory-hygiene
description: Audit documented persistent memory of people, plans and details. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Persistent Memory Hygiene

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Audit documented persistent memory of people, plans and details. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Ask what Pally remembers about you, grouped by people, plans and preferences.
2. Correct errors and order deletions explicitly, then confirm deletion.
3. Decide what must never be stored, such as codes or health details.
4. Repeat the audit after any big life change.

## Message to send

```text
Please handle this: Audit documented persistent memory of people, plans and details. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

The free core is documented at $0 with an unpublished numerical usage limit that refills through the week, and chat continues at the limit. Track your own task volume; do not assume a quota that Pally has not published.

## Evidence of done

A corrected memory list with deletions confirmed. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Stale memory acts confidently on old facts; a wrong preference applied silently is hard to spot.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Omar asks Pally to handle audit documented persistent memory of people, plans and details, supplying the records/memory in scope, the date range ending 2027-06-12, and what must be kept, corrected or deleted. The agent works read-only/draft-only first and returns an inventory of what is held where, corrections/deletions applied item by item, and an export or log you can keep outside the agent. Mid-run, the step "Correct errors and order deletions explicitly, then confirm deletion" is where Omar checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with corrected memory list with deletions confirmed, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **Deleting in one place leaves copies in memory, exports or connected apps, so the data quietly persists.** Recovery: list every copy location first, delete per location, and verify by searching for the item afterwards. Record the correction against this skill's inputs (the records/memory in scope, the date range ending 2027-06-12, and what must be kept, corrected or deleted) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of audit documented persistent memory of people, plans and details, not the whole task, and compare against the first result.
- **A correction overwrites the old value with no record, so a later dispute cannot be reconstructed.** Recovery: keep a dated change log (old, new, reason) outside the agent's own memory. Note it in the run log beside corrected memory list with deletions confirmed, with the date it was caught.
- **An export is produced but is incomplete or unreadable outside the product.** Recovery: open the export yourself, check record counts against the inventory, and treat gaps as NOT VERIFIED. Then re-check the promised evidence (corrected memory list with deletions confirmed) before closing the run.
- **Known limit bites: Stale memory acts confidently on old facts; a wrong preference applied silently is hard to spot.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — corrected memory list with deletions confirmed — checked against the source records, not the agent's summary.
- [ ] Record counts before/after reconcile, and a search for a deleted item returns nothing.
- [ ] The export opens outside the product and contains the fields the inventory promised.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Exports containing personal data are stored like credentials: named location, limited access, no public links (in this skill: the records/memory in scope, the date range ending 2027-06-12, and what must be kept, corrected or deleted).
- Deletion and sharing of records about other people need care: their data is not yours to publish — applied here to audit documented persistent memory of people, plans and details.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in audit documented persistent memory of people, plans and details; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: persistent memory of people, plans and preferences, with memory-hygiene and exit/export routes (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

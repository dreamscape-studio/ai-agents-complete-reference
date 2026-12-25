---
name: pally-notion-capture
description: Capture notes into connected Notion and retrieve them by message. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Notion Capture and Retrieval

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Capture notes into connected Notion and retrieve them by message. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Agree where captures land and how they are titled.
2. Include source and date in every captured note.
3. Test retrieval with a question whose answer you know.
4. Review the capture inbox weekly so it does not become a graveyard.

## Message to send

```text
Please handle this: Capture notes into connected Notion and retrieve them by message. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Connecting WhatsApp, iMessage, email, a read-only bank account and saved website logins is extensive exposure. Connect one account at a time, narrowest scope first, and keep a register with a revocation path for each.

## Evidence of done

Notes retrievable by a plain question, with sources attached. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Capture without retrieval is hoarding with extra steps.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Omar asks Pally to handle capture notes into connected Notion and retrieve them by message, supplying the records/memory in scope, the date range ending 2027-02-14, and what must be kept, corrected or deleted. The agent works read-only/draft-only first and returns an inventory of what is held where, corrections/deletions applied item by item, and an export or log you can keep outside the agent. Mid-run, the step "Include source and date in every captured note" is where Omar checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with notes retrievable by a plain question, with sources attached, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **Deleting in one place leaves copies in memory, exports or connected apps, so the data quietly persists.** Recovery: list every copy location first, delete per location, and verify by searching for the item afterwards. Record the correction against this skill's inputs (the records/memory in scope, the date range ending 2027-02-14, and what must be kept, corrected or deleted) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of capture notes into connected Notion and retrieve them by message, not the whole task, and compare against the first result.
- **A correction overwrites the old value with no record, so a later dispute cannot be reconstructed.** Recovery: keep a dated change log (old, new, reason) outside the agent's own memory. Note it in the run log beside notes retrievable by a plain question, with sources attached, with the date it was caught.
- **An export is produced but is incomplete or unreadable outside the product.** Recovery: open the export yourself, check record counts against the inventory, and treat gaps as NOT VERIFIED. Then re-check the promised evidence (notes retrievable by a plain question, with sources attached) before closing the run.
- **Known limit bites: Capture without retrieval is hoarding with extra steps.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — notes retrievable by a plain question, with sources attached — checked against the source records, not the agent's summary.
- [ ] Record counts before/after reconcile, and a search for a deleted item returns nothing.
- [ ] The export opens outside the product and contains the fields the inventory promised.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Exports containing personal data are stored like credentials: named location, limited access, no public links (in this skill: the records/memory in scope, the date range ending 2027-02-14, and what must be kept, corrected or deleted).
- Deletion and sharing of records about other people need care: their data is not yours to publish — applied here to capture notes into connected Notion and retrieve them by message.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in capture notes into connected Notion and retrieve them by message; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: persistent memory of people, plans and preferences, with memory-hygiene and exit/export routes (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

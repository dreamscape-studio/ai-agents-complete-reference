---
name: account-deletion-and-export-readiness
description: "Account Deletion And Export Readiness skill."
---

# Account Deletion And Export Readiness — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for preparing to leave Orbits without losing household records. Documented basis: account deletion and data rights. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

records inventory, exports, connected accounts, members. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Inventory critical records** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Save your own copies (export format NOT VERIFIED)** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Disconnect accounts** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Request deletion in product or by contact** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

an exit that does not strand the household. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Deletion has legal/backup exceptions; read the privacy policy first. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, list the household records and connections in our account so I can archive what matters before any deletion.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?

## Worked example

Illustrative run (values invented for this example). Priya asks Orbits (Bit) to handle preparing to leave Orbits without losing household records, supplying records inventory, exports, connected accounts, members. Concretely that means the records/memory in scope, the date range ending 2027-01-16, and what must be kept, corrected or deleted. The agent works read-only/draft-only first and returns an inventory of what is held where, corrections/deletions applied item by item, and an export or log you can keep outside the agent. Mid-run, the step "Save your own copies (export format NOT VERIFIED) — do this in Orbits/Bit and confirm the result in the app before moving on" is where Priya checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with an exit that does not strand the household, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **Deleting in one place leaves copies in memory, exports or connected apps, so the data quietly persists.** Recovery: list every copy location first, delete per location, and verify by searching for the item afterwards. Re-run only the affected part of preparing to leave Orbits without losing household records, not the whole task, and compare against the first result.
- **A correction overwrites the old value with no record, so a later dispute cannot be reconstructed.** Recovery: keep a dated change log (old, new, reason) outside the agent's own memory. Note it in the run log beside an exit that does not strand the household, with the date it was caught.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Then re-check the promised evidence (an exit that does not strand the household) before closing the run.
- **An export is produced but is incomplete or unreadable outside the product.** Recovery: open the export yourself, check record counts against the inventory, and treat gaps as NOT VERIFIED. Record the correction against this skill's inputs (records inventory, exports, connected accounts, members) so the next run starts clean.
- **Known limit bites: Deletion has legal/backup exceptions; read the privacy policy first.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — an exit that does not strand the household — checked against the source records, not the agent's summary.
- [ ] Record counts before/after reconcile, and a search for a deleted item returns nothing.
- [ ] The export opens outside the product and contains the fields the inventory promised.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Exports containing personal data are stored like credentials: named location, limited access, no public links (in this skill: records inventory, exports, connected accounts, members).
- Deletion and sharing of records about other people need care: their data is not yours to publish — applied here to preparing to leave Orbits without losing household records.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in preparing to leave Orbits without losing household records; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: What Bit knows / memory review, connected-account controls and account deletion/export routes (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

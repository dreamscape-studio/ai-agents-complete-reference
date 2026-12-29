---
name: sheets-summary-skill
description: "Skill: Sheets summary with formula checks for Pally — answering from a spreadsheet with totals recomputed. Use when you need to perform repeatably as a named skill this work with an explicit approval gate and evidence."
---

# Skill: Sheets summary with formula checks — Pally

[Pally overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Pricing and limits](../../pricing-and-limits.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Official sources win on conflict. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original writing under the repository MIT licence; no vendor text is copied.

## When to use

Use this to perform repeatably as a named skill answering from a spreadsheet with totals recomputed — with Pally, working through existing messaging apps (WhatsApp, iMessage, Telegram, RCS/SMS), outbound calls, its own phone number and email, connected work tools, and the optional Cloud Mac. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- sheet, question, definitions
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (answering from a spreadsheet with totals recomputed), inputs (sheet, question, definitions), surfaces allowed (existing messaging apps (WhatsApp, iMessage, Telegram, RCS/SMS), outbound calls, its own phone number and email, connected work tools, and the optional Cloud Mac), and the approval gate.
2. Start read-only or draft-only. Ask Pally to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (paying, booking, cancelling, calling, or sending anything in your name). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (summary with cells cited), record cost or usage, and write down what to do differently next run.

## Skill contract

- **Trigger:** you ask for answering from a spreadsheet with totals recomputed, or the named schedule fires.
- **Never:** paying, booking, cancelling, calling, or sending anything in your name without your explicit yes; never invent missing inputs.
- **Always:** return summary with cells cited, name unknowns, and record corrections.

## Approval gate

Stop and ask for an explicit yes before paying, booking, cancelling, calling, or sending anything in your name. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- summary with cells cited
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- stale sheets produce stale answers
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../../capabilities.md) are NOT VERIFIED.
- Pricing basis: the free core, the $95/month Cloud Mac add-on, and the unpublished numerical usage limit; confirm current terms in [pricing and limits](../../pricing-and-limits.md) before paying.

## Worked example

Illustrative run (values invented for this example). Karim asks Pally to handle answering from a spreadsheet with totals recomputed, supplying sheet, question, definitions. Concretely that means the records/memory in scope, the date range ending 2027-04-04, and what must be kept, corrected or deleted. The agent works read-only/draft-only first and returns an inventory of what is held where, corrections/deletions applied item by item, and an export or log you can keep outside the agent. Mid-run, the step "Start read-only or draft-only. Ask Pally to show its plan and the sources it will use before it changes anything" is where Karim checks the first small result against the source before anything proceeds. Run as the named skill, the same inputs and gate apply every time, so runs are comparable. The run closes with summary with cells cited, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **Deleting in one place leaves copies in memory, exports or connected apps, so the data quietly persists.** Recovery: list every copy location first, delete per location, and verify by searching for the item afterwards. Record the correction against this skill's inputs (sheet, question, definitions) so the next run starts clean.
- **The named skill is invoked with missing inputs and fills the gaps by guessing.** Recovery: stop at the missing input, name it, and resume only when it is supplied — invented inputs invalidate the evidence. Re-run only the affected part of answering from a spreadsheet with totals recomputed, not the whole task, and compare against the first result.
- **A correction overwrites the old value with no record, so a later dispute cannot be reconstructed.** Recovery: keep a dated change log (old, new, reason) outside the agent's own memory. Note it in the run log beside summary with cells cited, with the date it was caught.
- **An export is produced but is incomplete or unreadable outside the product.** Recovery: open the export yourself, check record counts against the inventory, and treat gaps as NOT VERIFIED. Then re-check the promised evidence (summary with cells cited) before closing the run.
- **Known limit bites: Stale sheets produce stale answers.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — summary with cells cited — checked against the source records, not the agent's summary.
- [ ] Record counts before/after reconcile, and a search for a deleted item returns nothing.
- [ ] The export opens outside the product and contains the fields the inventory promised.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Exports containing personal data are stored like credentials: named location, limited access, no public links (in this skill: sheet, question, definitions).
- Deletion and sharing of records about other people need care: their data is not yours to publish — applied here to answering from a spreadsheet with totals recomputed.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in answering from a spreadsheet with totals recomputed; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: persistent memory of people, plans and preferences, with memory-hygiene and exit/export routes (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

## Related

- [Pally overview](../../README.md)
- [Skills index](../README.md)
- [Capabilities](../../capabilities.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

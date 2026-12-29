---
name: what-bit-knows-audit-skill
description: "Skill: What Bit knows memory audit for Orbits — reviewing, editing, or removing saved details in Settings. Use when you need to perform repeatably as a named skill this work with an explicit approval gate and evidence."
---

# Skill: What Bit knows memory audit — Orbits

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Pricing and limits](../../pricing-and-limits.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original wording under the repository MIT licence; no vendor text is copied.

## When to use

Use this to perform repeatably as a named skill reviewing, editing, or removing saved details in Settings — with Orbits, working through the shared Home and private You spaces, Today screen and daily briefing, household email intelligence, lists, chores, records, and Bit by app chat, direct text, or family group chat. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- saved details list, corrections
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (reviewing, editing, or removing saved details in Settings), inputs (saved details list, corrections), surfaces allowed (the shared Home and private You spaces, Today screen and daily briefing, household email intelligence, lists, chores, records, and Bit by app chat, direct text, or family group chat), and the approval gate.
2. Start read-only or draft-only. Ask Bit to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (spending, booking, messaging outsiders, or changing another member's commitments). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (audit sheet with removals confirmed), record cost or usage, and write down what to do differently next run.

## Skill contract

- **Trigger:** you ask for reviewing, editing, or removing saved details in Settings, or the named schedule fires.
- **Never:** spending, booking, messaging outsiders, or changing another member's commitments without your explicit yes; never invent missing inputs.
- **Always:** return audit sheet with removals confirmed, name unknowns, and record corrections.

## Approval gate

Stop and ask for an explicit yes before spending, booking, messaging outsiders, or changing another member's commitments. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- audit sheet with removals confirmed
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- imported context does not recreate events or connections
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../../capabilities.md) are NOT VERIFIED.
- Pricing basis: the conflicting free-versus-membership signals; confirm price and period at checkout; confirm current terms in [pricing and limits](../../pricing-and-limits.md) before paying.

## Worked example

Illustrative run (values invented for this example). Karim asks Orbits (Bit) to handle reviewing, editing, or removing saved details in Settings, supplying saved details list, corrections. Concretely that means the records/memory in scope, the date range ending 2027-06-27, and what must be kept, corrected or deleted. The agent works read-only/draft-only first and returns an inventory of what is held where, corrections/deletions applied item by item, and an export or log you can keep outside the agent. Mid-run, the step "Start read-only or draft-only. Ask Bit to show its plan and the sources it will use before it changes anything" is where Karim checks the first small result against the source before anything proceeds. Run as the named skill, the same inputs and gate apply every time, so runs are comparable. The run closes with audit sheet with removals confirmed, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **Deleting in one place leaves copies in memory, exports or connected apps, so the data quietly persists.** Recovery: list every copy location first, delete per location, and verify by searching for the item afterwards. Record the correction against this skill's inputs (saved details list, corrections) so the next run starts clean.
- **The named skill is invoked with missing inputs and fills the gaps by guessing.** Recovery: stop at the missing input, name it, and resume only when it is supplied — invented inputs invalidate the evidence. Re-run only the affected part of reviewing, editing, or removing saved details in Settings, not the whole task, and compare against the first result.
- **A correction overwrites the old value with no record, so a later dispute cannot be reconstructed.** Recovery: keep a dated change log (old, new, reason) outside the agent's own memory. Note it in the run log beside audit sheet with removals confirmed, with the date it was caught.
- **An export is produced but is incomplete or unreadable outside the product.** Recovery: open the export yourself, check record counts against the inventory, and treat gaps as NOT VERIFIED. Then re-check the promised evidence (audit sheet with removals confirmed) before closing the run.
- **Known limit bites: Imported context does not recreate events or connections.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — audit sheet with removals confirmed — checked against the source records, not the agent's summary.
- [ ] Record counts before/after reconcile, and a search for a deleted item returns nothing.
- [ ] The export opens outside the product and contains the fields the inventory promised.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Exports containing personal data are stored like credentials: named location, limited access, no public links (in this skill: saved details list, corrections).
- Deletion and sharing of records about other people need care: their data is not yours to publish — applied here to reviewing, editing, or removing saved details in Settings.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in reviewing, editing, or removing saved details in Settings; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: What Bit knows / memory review, connected-account controls and account deletion/export routes (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

## Related

- [Orbits overview](../../README.md)
- [Skills index](../README.md)
- [Capabilities](../../capabilities.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

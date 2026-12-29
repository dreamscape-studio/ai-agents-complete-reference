---
name: document-staleness-sweep-skill
description: "Skill: document staleness sweep for OpenAI dots — finding shared documents whose facts no longer match newer sources. Use when you need to perform repeatably as a named skill this work with an explicit approval gate and evidence."
---

# Skill: document staleness sweep — OpenAI dots

[OpenAI dots overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Pricing and limits](../../pricing-and-limits.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenAI. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original writing under the repository MIT licence; no vendor text is copied.

## When to use

Use this to perform repeatably as a named skill finding shared documents whose facts no longer match newer sources — with OpenAI dots, working through Activity View, the dot's cloud computer and browser, connected apps through plugins, Custom Rules, and auto-review. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- document list, source of truth per topic
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (finding shared documents whose facts no longer match newer sources), inputs (document list, source of truth per topic), surfaces allowed (Activity View, the dot's cloud computer and browser, connected apps through plugins, Custom Rules, and auto-review), and the approval gate.
2. Start read-only or draft-only. Ask your dot to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (sending, spending, deleting, sharing, or granting new access). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (stale-fact list with proposed draft edits), record cost or usage, and write down what to do differently next run.

## Skill contract

- **Trigger:** you ask for finding shared documents whose facts no longer match newer sources, or the named schedule fires.
- **Never:** sending, spending, deleting, sharing, or granting new access without your explicit yes; never invent missing inputs.
- **Always:** return stale-fact list with proposed draft edits, name unknowns, and record corrections.

## Approval gate

Stop and ask for an explicit yes before sending, spending, deleting, sharing, or granting new access. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- stale-fact list with proposed draft edits
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- edits are proposals until an owner approves
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../../capabilities.md) are NOT VERIFIED.
- Pricing basis: Plus/Pro/Business plan terms and the unpublished deeper-work allowance; confirm current terms in [pricing and limits](../../pricing-and-limits.md) before paying.

## Worked example

Illustrative run (values invented for this example). Jonas asks OpenAI dots to handle finding shared documents whose facts no longer match newer sources, supplying document list, source of truth per topic. Concretely that means the records/memory in scope, the date range ending 2027-02-23, and what must be kept, corrected or deleted. The agent works read-only/draft-only first and returns an inventory of what is held where, corrections/deletions applied item by item, and an export or log you can keep outside the agent. Mid-run, the step "Start read-only or draft-only. Ask your dot to show its plan and the sources it will use before it changes anything" is where Jonas checks the first small result against the source before anything proceeds. Run as the named skill, the same inputs and gate apply every time, so runs are comparable. The run closes with stale-fact list with proposed draft edits, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **Deleting in one place leaves copies in memory, exports or connected apps, so the data quietly persists.** Recovery: list every copy location first, delete per location, and verify by searching for the item afterwards. Note it in the run log beside stale-fact list with proposed draft edits, with the date it was caught.
- **A correction overwrites the old value with no record, so a later dispute cannot be reconstructed.** Recovery: keep a dated change log (old, new, reason) outside the agent's own memory. Then re-check the promised evidence (stale-fact list with proposed draft edits) before closing the run.
- **An export is produced but is incomplete or unreadable outside the product.** Recovery: open the export yourself, check record counts against the inventory, and treat gaps as NOT VERIFIED. Record the correction against this skill's inputs (document list, source of truth per topic) so the next run starts clean.
- **The named skill is invoked with missing inputs and fills the gaps by guessing.** Recovery: stop at the missing input, name it, and resume only when it is supplied — invented inputs invalidate the evidence. Re-run only the affected part of finding shared documents whose facts no longer match newer sources, not the whole task, and compare against the first result.
- **Known limit bites: Edits are proposals until an owner approves.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — stale-fact list with proposed draft edits — checked against the source records, not the agent's summary.
- [ ] Record counts before/after reconcile, and a search for a deleted item returns nothing.
- [ ] The export opens outside the product and contains the fields the inventory promised.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Exports containing personal data are stored like credentials: named location, limited access, no public links (in this skill: document list, source of truth per topic).
- Deletion and sharing of records about other people need care: their data is not yours to publish — applied here to finding shared documents whose facts no longer match newer sources.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in finding shared documents whose facts no longer match newer sources; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: the dot's memory (seeded from ChatGPT memory, then its own, including from connected apps) and Activity review (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

## Related

- [OpenAI dots overview](../../README.md)
- [Skills index](../README.md)
- [Capabilities](../../capabilities.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

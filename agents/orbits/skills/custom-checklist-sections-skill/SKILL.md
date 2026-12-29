---
name: custom-checklist-sections-skill
description: "Skill: custom checklist sections design for Orbits — sections that match how your household actually shops or packs. Use when you need to perform repeatably as a named skill this work with an explicit approval gate and evidence."
---

# Skill: custom checklist sections design — Orbits

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Pricing and limits](../../pricing-and-limits.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original wording under the repository MIT licence; no vendor text is copied.

## When to use

Use this to perform repeatably as a named skill sections that match how your household actually shops or packs — with Orbits, working through the shared Home and private You spaces, Today screen and daily briefing, household email intelligence, lists, chores, records, and Bit by app chat, direct text, or family group chat. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- list type, sections, order
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (sections that match how your household actually shops or packs), inputs (list type, sections, order), surfaces allowed (the shared Home and private You spaces, Today screen and daily briefing, household email intelligence, lists, chores, records, and Bit by app chat, direct text, or family group chat), and the approval gate.
2. Start read-only or draft-only. Ask Bit to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (spending, booking, messaging outsiders, or changing another member's commitments). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (sectioned list tested once), record cost or usage, and write down what to do differently next run.

## Skill contract

- **Trigger:** you ask for sections that match how your household actually shops or packs, or the named schedule fires.
- **Never:** spending, booking, messaging outsiders, or changing another member's commitments without your explicit yes; never invent missing inputs.
- **Always:** return sectioned list tested once, name unknowns, and record corrections.

## Approval gate

Stop and ask for an explicit yes before spending, booking, messaging outsiders, or changing another member's commitments. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- sectioned list tested once
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- too many sections slow capture
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../../capabilities.md) are NOT VERIFIED.
- Pricing basis: the conflicting free-versus-membership signals; confirm price and period at checkout; confirm current terms in [pricing and limits](../../pricing-and-limits.md) before paying.

## Worked example

Illustrative run (values invented for this example). Priya asks Orbits (Bit) to handle sections that match how your household actually shops or packs, supplying list type, sections, order. Concretely that means household members and owners by name, the rooms/items in scope, due dates around 2027-03-24, and what stays private (You) versus shared (Home). The agent works read-only/draft-only first and returns an owned, dated list/plan where each item has one named owner, a due date and the right visibility, plus overdue items surfaced separately. Mid-run, the step "Start read-only or draft-only. Ask Bit to show its plan and the sources it will use before it changes anything" is where Priya checks the first small result against the source before anything proceeds. Run as the named skill, the same inputs and gate apply every time, so runs are comparable. The run closes with sectioned list tested once, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **An item is assigned to 'the household' with no single owner, so nobody does it.** Recovery: reassign to one named person with a date, and put the unowned remainder in an explicit unassigned list. Re-run only the affected part of sections that match how your household actually shops or packs, not the whole task, and compare against the first result.
- **A private item (health, money, a surprise) lands in the shared space and is visible to everyone invited.** Recovery: move it back to private immediately, check who could have seen it, and tighten the default visibility for that category. Note it in the run log beside sectioned list tested once, with the date it was caught.
- **The named skill is invoked with missing inputs and fills the gaps by guessing.** Recovery: stop at the missing input, name it, and resume only when it is supplied — invented inputs invalidate the evidence. Then re-check the promised evidence (sectioned list tested once) before closing the run.
- **A recurring item keeps regenerating after it was completed or cancelled once.** Recovery: distinguish completing one occurrence from ending the series, and confirm which you meant before the next cycle. Record the correction against this skill's inputs (list type, sections, order) so the next run starts clean.
- **Known limit bites: Too many sections slow capture.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — sectioned list tested once — checked against the source records, not the agent's summary.
- [ ] Each item shows owner, date and visibility, and shared items contain nothing private.
- [ ] Overdue items are listed with how long they have been waiting, not silently rolled forward.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Children and guests get only the visibility their role needs; account-holder responsibility for invited members stays with you (in this skill: list type, sections, order).
- Alarm codes, full card numbers and government IDs never go into shared records, notes or chat — applied here to sections that match how your household actually shops or packs.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in sections that match how your household actually shops or packs; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: the shared Home calendar synced with Apple/Google/Outlook calendars, conflict detection, chores with owners and overdue view, and the daily briefing (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

## Related

- [Orbits overview](../../README.md)
- [Skills index](../README.md)
- [Capabilities](../../capabilities.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

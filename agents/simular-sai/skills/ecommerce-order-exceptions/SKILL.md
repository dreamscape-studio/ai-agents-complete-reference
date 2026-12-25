---
name: ecommerce-order-exceptions
description: Surface order exceptions across store and fulfilment portals. Use with Simular Sai when this work recurs across apps or has no API.
---

# E-commerce order exceptions

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Surface order exceptions across store and fulfilment portals.

## Machine and trust zone
Run it on your own Windows PC via BYOD when a logged-in desktop app or local network resource is required, with sensitive apps closed first. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Compare orders, payments and shipments in the named portals.
2. List paid-not-shipped, shipped-not-paid and address problems.
3. Draft customer messages unsent.
4. Refund nothing.

## Approval boundary
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Evidence and review
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a supplier order that must go out before a price rise takes effect on Monday. The job: Surface order exceptions across store and fulfilment portals.

- **Input — Source named in the skill instructions:** "Compare orders, payments and shipments in the named portals" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — compare orders, payments and shipments in the named portals; then list paid-not-shipped, shipped-not-paid and address problems; then draft customer messages unsent. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. In this scenario that arrives as an exception queue with evidence attached, separate from the clean items, dated and checkable against the source in under a minute.

Boundary in play: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Compare orders, payments and shipments in the named portals" goes wrong in that the checking step compares against the agent's own summary instead of the source, so an early error validates itself. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of e-commerce order exceptions.
- **Failure:** An exception (damaged, returned, short-shipped) is forced into the normal flow and corrupts the records. **Recovery:** queue exceptions with photos/evidence for a human decision instead of normalising them away; here that means pausing e-commerce order exceptions and confirming source named in the skill instructions with the owner before continuing.
- **Failure:** A supplier changes price, pack size or bank details and the order goes through on old assumptions. **Recovery:** re-confirm price and destination at order time; changed bank details are verified out of band; for e-commerce order exceptions, re-check source named in the skill instructions against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Open one changed listing/order as a customer would see it (for e-commerce order exceptions, against source named in the skill instructions).
- [ ] Confirm exception items are queued with evidence, not silently closed (for e-commerce order exceptions, against source named in the skill instructions).
- [ ] Boundary held: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.
- [ ] Uncertain, skipped or guessed items in e-commerce order exceptions are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Supplier bank-detail changes are treated as a fraud signal until verified through a known channel — in e-commerce order exceptions this protects unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- Orders, payments and published listing changes are approval-gated with totals and destinations shown.
- Customer personal data from orders stays in the order system; it is not copied into chats or spreadsheets unnecessarily.
- Skill-specific boundary for e-commerce order exceptions: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Capability grounding and NOT VERIFIED

Documented basis: whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): draft-only by default for anything outbound — sending, paying, publishing and deleting stay approval-gated in Sai Needs You, even after a routine is trusted.

NOT VERIFIED: the full one-click Tools catalogue was NOT VERIFIED from the pages checked. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.

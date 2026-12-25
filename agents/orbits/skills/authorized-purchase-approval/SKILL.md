---
name: authorized-purchase-approval
description: "Authorized Purchase Approval skill."
---

# Authorized Purchase Approval — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for gating any purchase Bit makes behind exact-total approval. Documented basis: announced authorised purchases. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

item, seller, budget, delivery, returns. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Require exact item and seller** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Show total with taxes and delivery** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Read returns and cancellation** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Approve the exact total in writing** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

purchases that match the approved brief. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Never approve a category; approve an exact total. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, research [item] under [budget]. Show exact total and returns. Do not buy until I approve that total.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?

## Worked example

Illustrative run (values invented for this example). Tom asks Orbits (Bit) to handle gating any purchase Bit makes behind exact-total approval, supplying item, seller, budget, delivery, returns. Concretely that means the last two statements/bills (e.g. $145 last cycle, $455 this cycle), a $25 alert threshold, and the account nickname (never the full number). The agent works read-only/draft-only first and returns a side-by-side table of old vs new amounts, the exact line items that changed, draft questions for the provider, and one recommended next step — with nothing paid, disputed or cancelled yet. Mid-run, the step "Show total with taxes and delivery — do this in Orbits/Bit and confirm the result in the app before moving on" is where Tom checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with purchases that match the approved brief, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A charge is flagged that turns out to be a legitimate annual renewal or a tax/fee change.** Recovery: mark it explained with the source line cited, add it to the known-recurring list, and re-run so the same item is not flagged again next cycle. Note it in the run log beside purchases that match the approved brief, with the date it was caught.
- **Amounts are read from a summary email instead of the statement, so a pending or reversed item distorts the total.** Recovery: reconcile against the statement itself, label pending items separately, and restate the difference before any provider contact. Then re-check the promised evidence (purchases that match the approved brief) before closing the run.
- **The provider reply quotes a credit or new rate that never appears on the next bill.** Recovery: keep the promise in an open-items list with the promised date, and check the next statement line by line before closing the task. Record the correction against this skill's inputs (item, seller, budget, delivery, returns) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of gating any purchase Bit makes behind exact-total approval, not the whole task, and compare against the first result.
- **Known limit bites: Never approve a category; approve an exact total.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — purchases that match the approved brief — checked against the source records, not the agent's summary.
- [ ] Every amount in the output traces to a statement/bill line you can point at, not to a summary.
- [ ] The threshold arithmetic is shown (new minus old), and any unexplained remainder is named, not rounded away.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never share full card numbers, bank credentials or one-time codes in chat; account nicknames and last-four digits are enough for this work (in this skill: item, seller, budget, delivery, returns).
- Read-only review never becomes a payment, dispute or plan-change instruction without a separate explicit approval naming the exact amount and recipient — applied here to gating any purchase Bit makes behind exact-total approval.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in gating any purchase Bit makes behind exact-total approval; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: household email intelligence for bills and the service-provider directory; reminders and records, with payment kept in your hands (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

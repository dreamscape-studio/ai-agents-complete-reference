---
name: bill-email-to-reminder
description: "Bill Email To Reminder skill."
---

# Bill Email To Reminder — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for turning bill emails into due-date reminders without delegating payment. Documented basis: email intelligence for bills. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

biller, amount, due date, autopay status. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **Verify amount and due date** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Mark autopay or manual** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Assign payer** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Set reminder before due date** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

a bill queue with owners and dates. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Reminder is not payment; never share bank credentials in chat. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, propose reminders for bills found in email, showing amount, due date and autopay clues. Do not pay anything.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?

## Worked example

Illustrative run (values invented for this example). Priya asks Orbits (Bit) to handle turning bill emails into due-date reminders without delegating payment, supplying biller, amount, due date, autopay status. Concretely that means the last two statements/bills (e.g. $92 last cycle, $262 this cycle), a $12 alert threshold, and the account nickname (never the full number). The agent works read-only/draft-only first and returns a side-by-side table of old vs new amounts, the exact line items that changed, draft questions for the provider, and one recommended next step — with nothing paid, disputed or cancelled yet. Mid-run, the step "Mark autopay or manual — do this in Orbits/Bit and confirm the result in the app before moving on" is where Priya checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with a bill queue with owners and dates, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A charge is flagged that turns out to be a legitimate annual renewal or a tax/fee change.** Recovery: mark it explained with the source line cited, add it to the known-recurring list, and re-run so the same item is not flagged again next cycle. Re-run only the affected part of turning bill emails into due-date reminders without delegating payment, not the whole task, and compare against the first result.
- **Amounts are read from a summary email instead of the statement, so a pending or reversed item distorts the total.** Recovery: reconcile against the statement itself, label pending items separately, and restate the difference before any provider contact. Note it in the run log beside a bill queue with owners and dates, with the date it was caught.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Then re-check the promised evidence (a bill queue with owners and dates) before closing the run.
- **The provider reply quotes a credit or new rate that never appears on the next bill.** Recovery: keep the promise in an open-items list with the promised date, and check the next statement line by line before closing the task. Record the correction against this skill's inputs (biller, amount, due date, autopay status) so the next run starts clean.
- **Known limit bites: Reminder is not payment; never share bank credentials in chat.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — a bill queue with owners and dates — checked against the source records, not the agent's summary.
- [ ] Every amount in the output traces to a statement/bill line you can point at, not to a summary.
- [ ] The threshold arithmetic is shown (new minus old), and any unexplained remainder is named, not rounded away.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never share full card numbers, bank credentials or one-time codes in chat; account nicknames and last-four digits are enough for this work (in this skill: biller, amount, due date, autopay status).
- Read-only review never becomes a payment, dispute or plan-change instruction without a separate explicit approval naming the exact amount and recipient — applied here to turning bill emails into due-date reminders without delegating payment.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in turning bill emails into due-date reminders without delegating payment; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: household email intelligence for bills and the service-provider directory; reminders and records, with payment kept in your hands (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

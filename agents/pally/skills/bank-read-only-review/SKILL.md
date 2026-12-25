---
name: pally-bank-read-only-review
description: Use the documented read-only linked bank account safely. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Read-Only Bank Review

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Use the documented read-only linked bank account safely. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Confirm the connection is read-only and record how to revoke it.
2. Ask for unusual charges, duplicate subscriptions and upcoming large debits.
3. Never let a review become a payment instruction.
4. Check any flagged charge against your own statement.

## Message to send

```text
Please handle this: Use the documented read-only linked bank account safely. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Cloud Mac is an optional $95/month add-on: an always-on Mac signed in to your Apple Account, documented for terminal and iMessage access and website tasks that need a real Mac session. It also means trusting Pally with that Apple Account on a Pally-operated machine.

## Evidence of done

A flagged-charges list you verified against your statement. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Treating read-only as risk-free; transaction history is sensitive even without payment power.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Sofia asks Pally to handle the documented read-only linked bank account safely, supplying the last two statements/bills (e.g. $168 last cycle, $218 this cycle), a $48 alert threshold, and the account nickname (never the full number). The agent works read-only/draft-only first and returns a side-by-side table of old vs new amounts, the exact line items that changed, draft questions for the provider, and one recommended next step — with nothing paid, disputed or cancelled yet. Mid-run, the step "Ask for unusual charges, duplicate subscriptions and upcoming large debits" is where Sofia checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with flagged-charges list you verified against your statement, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A charge is flagged that turns out to be a legitimate annual renewal or a tax/fee change.** Recovery: mark it explained with the source line cited, add it to the known-recurring list, and re-run so the same item is not flagged again next cycle. Re-run only the affected part of the documented read-only linked bank account safely, not the whole task, and compare against the first result.
- **Amounts are read from a summary email instead of the statement, so a pending or reversed item distorts the total.** Recovery: reconcile against the statement itself, label pending items separately, and restate the difference before any provider contact. Note it in the run log beside flagged-charges list you verified against your statement, with the date it was caught.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Then re-check the promised evidence (flagged-charges list you verified against your statement) before closing the run.
- **The provider reply quotes a credit or new rate that never appears on the next bill.** Recovery: keep the promise in an open-items list with the promised date, and check the next statement line by line before closing the task. Record the correction against this skill's inputs (the last two statements/bills (e.g. $168 last cycle, $218 this cycle), a $48 alert threshold, and the account nickname (never the full number)) so the next run starts clean.
- **Known limit bites: Treating read-only as risk-free; transaction history is sensitive even without payment power.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — flagged-charges list you verified against your statement — checked against the source records, not the agent's summary.
- [ ] Every amount in the output traces to a statement/bill line you can point at, not to a summary.
- [ ] The threshold arithmetic is shown (new minus old), and any unexplained remainder is named, not rounded away.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Never share full card numbers, bank credentials or one-time codes in chat; account nicknames and last-four digits are enough for this work (in this skill: the last two statements/bills (e.g. $168 last cycle, $218 this cycle), a $48 alert threshold, and the account nickname (never the full number)).
- Read-only review never becomes a payment, dispute or plan-change instruction without a separate explicit approval naming the exact amount and recipient — applied here to the documented read-only linked bank account safely.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in the documented read-only linked bank account safely; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: web bookings and purchases with confirmation for unapproved actions, plus the documented read-only linked bank account where connected (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

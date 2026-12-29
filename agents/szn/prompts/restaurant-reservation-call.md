# Restaurant reservation call

[szn overview](../README.md) | [Category index](README.md)

Delegate a table booking call.

> Grounding: szn is documented as an early-preview / invitation-gated, messaging-first assistant (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25; treat every unconfirmed capability below as conditional on it being available in your account.

## Ready-to-copy prompt

```text
Please call [restaurant] to ask for a table for [party size] on [date] between [times, timezone]. You may share my name and a callback number. Do not agree to a deposit or set menu without asking me. Report the name the booking is under, any reference, and cancellation terms; if nothing fits, report the two closest times and stop
```

## Fill before sending

- `[restaurant]` — replace with a specific value; never send the bracket itself
- `[party size]` — replace with a specific value; never send the bracket itself
- `[date]` — replace with a specific value; never send the bracket itself
- `[times, timezone]` — replace with a specific value; never send the bracket itself

## Tighten it

- Add a per-task ceiling and a report-back deadline with timezone if either is missing.
- Name the evidence you expect: confirmation number, exact sent text, tally, or source links.
- State the fallback: stop and report, or the one named alternative. Silence near a deadline is the worst outcome.

## If the reply is vague

Ask szn to restate goal, constraints, approval gate and evidence, and to mark anything it cannot document as NOT VERIFIED. Do not approve execution from a paraphrase that drops a constraint.

## Caution

Do not use for venues where a no-show fee could be charged without your approval.

## Record it

Log the outcome, cost or credits, evidence checked and any rule you changed. During early preview, your own dated log is more reliable than memory, secondary reporting, or an undocumented behaviour change. Where a fact above could not be confirmed from official sources checked 2026-12-25, it is marked NOT VERIFIED and should limit how much authority you grant.

## Copy-ready prompt

```text
Help me with restaurant reservation call.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

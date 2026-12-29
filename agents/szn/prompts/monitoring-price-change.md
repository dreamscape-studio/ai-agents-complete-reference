# Monitor a price or availability change

[szn overview](../README.md) | [Category index](README.md)

Watch a signal, report only change.

> Grounding: szn is documented as an early-preview / invitation-gated, messaging-first assistant (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25; treat every unconfirmed capability below as conditional on it being available in your account.

## Ready-to-copy prompt

```text
Watch [item/service] and message me only if [price falls below amount / availability opens / terms change]. Include what changed, when you saw it, and the source link. Check no more often than [frequency] and stop on [date]
```

## Fill before sending

- `[item/service]` — replace with a specific value; never send the bracket itself
- `[price falls below amount / availability opens / terms change]` — replace with a specific value; never send the bracket itself
- `[frequency]` — replace with a specific value; never send the bracket itself
- `[date]` — replace with a specific value; never send the bracket itself

## Tighten it

- Add a per-task ceiling and a report-back deadline with timezone if either is missing.
- Name the evidence you expect: confirmation number, exact sent text, tally, or source links.
- State the fallback: stop and report, or the one named alternative. Silence near a deadline is the worst outcome.

## If the reply is vague

Ask szn to restate goal, constraints, approval gate and evidence, and to mark anything it cannot document as NOT VERIFIED. Do not approve execution from a paraphrase that drops a constraint.

## Caution

Monitoring reliability in preview is NOT VERIFIED; do not rely on it for a hard deadline.

## Record it

Log the outcome, cost or credits, evidence checked and any rule you changed. During early preview, your own dated log is more reliable than memory, secondary reporting, or an undocumented behaviour change. Where a fact above could not be confirmed from official sources checked 2026-12-25, it is marked NOT VERIFIED and should limit how much authority you grant.

## Copy-ready prompt

```text
Help me with monitoring price change.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

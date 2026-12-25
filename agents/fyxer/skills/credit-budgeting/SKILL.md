---
name: fyxer-credit-budgeting
description: Forecast monthly credit use across sorting, recording, chat, and Flows against plan allowances. Use with Fyxer in Gmail or Outlook, Slack, Teams, calendar, and meetings.
---

# Credit Budgeting



[Fyxer reference](../../README.md) | [skills index](../README.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends. Verify plan features and prices at fyxer.com/pricing.

## Focus
Forecast monthly credit use across sorting, recording, chat, and Flows against plan allowances.

## Steps
1. Count expected emails divided by five.
2. Count recording hours times sixty.
3. Add chat messages times twenty and Flow runs times five.
4. Compare with 400, 3000, or 6000 allowances.

## Guardrails
- Keep client context separated: one client per Space and channel.
- Verify dates, numbers, names, and commitments against the source thread or recording before acting.
- Watch credits: sorting 0.2/email, recording 1/minute, chat 20/message, Flow 5/run (2026-12-25 pricing).
- Shared mailboxes are unsupported; each person connects their own Gmail or Outlook.

## Done when
The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.

## Worked example

One concrete run, with invented data, of the job above — forecast monthly credit use across sorting, recording, chat, and Flows against plan allowances:

- **Input:** the account, seat, or usage page as it stands today, the named owner for this decision, and the current settings or membership list to diff against — concretely, a list covering Monday 7 September to the end of that month, including one item of $467 from Copperline Media and one suspiciously round $821 entry with no receipt.
- **Run:** the run follows the steps above, beginning: count expected emails divided by five; the step that decides quality here is: compare with 400, 3000, or 6000 allowances.
- **Output:** the finished result of credit budgeting, covering the case above, with Sara Lindqvist named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** Sara Lindqvist reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Totals that do not reconcile.** Symptom: the headline total differs from the sum of the listed rows because a row was edited after the total was computed. Recovery: recompute from the rows, show the arithmetic, and never hand-adjust a total to match an expected figure.
- **Currency, tax, or period silently mixed.** Symptom: figures from two currencies, or gross and net amounts, are added together as if comparable. Recovery: label every figure with currency, tax basis, and period, and refuse to total across labels.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "add chat messages times twenty and Flow runs times five" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: the account, seat, or usage page as it stands today.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.
- [ ] Spot-check the largest figure and one random figure against the source document, not against the summary.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- No payment, purchase, top-up, or price commitment is made inside this skill; amounts above the ceiling you set stop the run for your explicit yes.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "The human send gate"): Fyxer drafts and labels but never sends email on your behalf; keep it that way in your own process, especially where money, deadlines, legal positions, or health data are touched.
- Least access for this job: the following are in scope — the account, seat, or usage page as it stands today, the named owner for this decision, and the current settings or membership list to diff against — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: verify dates, numbers, names, and commitments against the source thread or recording before acting.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("What it is not") documents the documented limits — not a CRM or project-management replacement, no Apple Mail yet, shared mailboxes unsupported — which bound what this skill can promise. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The human send gate"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

---
name: fyxer-flow-design
description: Design a plain-language Flow with trigger, inputs, destination, and credit budget. Use with Fyxer in Gmail or Outlook, Slack, Teams, calendar, and meetings.
---

# Flow Design



[Fyxer reference](../../README.md) | [skills index](../README.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends. Verify plan features and prices at fyxer.com/pricing.

## Focus
Design a plain-language Flow with trigger, inputs, destination, and credit budget.

## Steps
1. State trigger and destination in one sentence.
2. Estimate runs per month times five credits.
3. Deliver to the channel the team already reads.
4. Review output quality after the first week.

## Guardrails
- Keep client context separated: one client per Space and channel.
- Verify dates, numbers, names, and commitments against the source thread or recording before acting.
- Watch credits: sorting 0.2/email, recording 1/minute, chat 20/message, Flow 5/run (2026-12-25 pricing).
- Shared mailboxes are unsupported; each person connects their own Gmail or Outlook.

## Done when
The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.

## Worked example

One concrete run, with invented data, of the job above — design a plain-language Flow with trigger, inputs, destination, and credit budget:

- **Input:** the recurring job described in plain language, its trigger or schedule, and the destination the result is delivered to — concretely, a small job against a test copy of the Mossfield School setup, with one known-good example to match and a rollback note written before starting.
- **Run:** the run follows the steps above, beginning: state trigger and destination in one sentence; the step that decides quality here is: review output quality after the first week.
- **Output:** the finished result of flow design for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Sara Lindqvist instead of guessed.
- **Human gate:** nothing leaves this run until Sara Lindqvist has checked the output against the source material named under Input.

## Failure modes and recovery

- **Works on the demo, breaks on real data.** Symptom: the happy path passes while empty, duplicate, or malformed real inputs crash or corrupt the result. Recovery: run the known-good example plus one empty and one malformed case, and keep the rollback path tested, not theoretical.
- **Broad permission granted for a narrow job.** Symptom: a connector, terminal, or automation ends up able to read or change far more than this task needs. Recovery: scope access to the named folders, accounts, and actions, and revoke or narrow it when the job ends.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "deliver to the channel the team already reads" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: the recurring job described in plain language.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.
- [ ] The result is reproduced from the recorded inputs and instruction, and the test cases — including the failing ones — are shown, not summarised away.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- No production system, live account, or irreversible command is touched from this skill without a separate explicit approval naming the exact action.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "The human send gate"): Fyxer drafts and labels but never sends email on your behalf; keep it that way in your own process, especially where money, deadlines, legal positions, or health data are touched.
- Least access for this job: the following are in scope — the recurring job described in plain language, its trigger or schedule, and the destination the result is delivered to — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: verify dates, numbers, names, and commitments against the source thread or recording before acting.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Spaces and Flows") documents a Space gathering one client, deal, or project's mail and meetings, and Flows running recurring plain-language routines on a schedule or trigger. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The human send gate"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

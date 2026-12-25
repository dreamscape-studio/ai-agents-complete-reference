---
name: fyxer-account-management-renewals
description: Use Spaces and a renewal-watch Flow to flag quiet accounts before renewal dates. Use with Fyxer in Gmail or Outlook, Slack, Teams, calendar, and meetings.
---

# Account Management Renewals



[Fyxer reference](../../README.md) | [skills index](../README.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends. Verify plan features and prices at fyxer.com/pricing.

## Focus
Use Spaces and a renewal-watch Flow to flag quiet accounts before renewal dates.

## Steps
1. One Space per account with renewal date visible.
2. Flow flags accounts with no contact inside sixty days.
3. Assign an owner to every flag.
4. Record the save or loss reason.

## Guardrails
- Keep client context separated: one client per Space and channel.
- Verify dates, numbers, names, and commitments against the source thread or recording before acting.
- Watch credits: sorting 0.2/email, recording 1/minute, chat 20/message, Flow 5/run (2026-12-25 pricing).
- Shared mailboxes are unsupported; each person connects their own Gmail or Outlook.

## Done when
The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.

## Worked example

One concrete run, with invented data, of the job above — use Spaces and a renewal-watch Flow to flag quiet accounts before renewal dates:

- **Input:** the source material this skill operates on, named explicitly in the brief, the owner of the result, and the approval boundary decided before the run — concretely, one active matter for Mossfield School owned by Elena Rossi, last touched Thursday 21 May, with one promise outstanding.
- **Run:** the run follows the steps above, beginning: one Space per account with renewal date visible; the step that decides quality here is: flow flags accounts with no contact inside sixty days.
- **Output:** the finished result of account management renewals for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Elena Rossi instead of guessed.
- **Human gate:** nothing leaves this run until Elena Rossi has checked the output against the source material named under Input.

## Failure modes and recovery

- **Client contexts bleeding together.** Symptom: detail from one client's matter surfaces in another client's summary, draft, or shared space. Recovery: keep one client per space, channel, and thread; check names and attachments against the intended client before anything is shared.
- **Stale status reported as current.** Symptom: the digest repeats last week's position because the newest thread or call was never pulled in. Recovery: date every status claim and pull the most recent source before reporting; flag anything older than the reporting window.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "assign an owner to every flag" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: the source material this skill operates on, named explicitly in the brief.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.
- [ ] Every client named in the output is the intended client, and each status line carries a date and a source.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Client material is visible only to the people named for that client; sharing wider is a separate decision, never a side effect.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "Team privacy boundary"): teammates and admins cannot see your inbox, drafts, categories, or recordings unless shared or invited, so the risk surface is exactly what you share — review membership and revoke promptly.
- Least access for this job: the following are in scope — the source material this skill operates on, named explicitly in the brief, the owner of the result, and the approval boundary decided before the run — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: verify dates, numbers, names, and commitments against the source thread or recording before acting.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Email: labels first, drafts second") documents incoming mail sorted into categories such as To respond, FYI, and Marketing, with reply drafts left in your drafts for your review — Fyxer states it does not send email on your behalf. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Team privacy boundary"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

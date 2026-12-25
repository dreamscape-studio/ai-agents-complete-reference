---
name: fyxer-hubspot-mismatch-spotting
description: Compare HubSpot deal status against meeting agreements and flag mismatches for the owner. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# HubSpot mismatch spotting — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Compare HubSpot deal status against meeting agreements and flag mismatches for the owner.

## Inputs

- deal list
- meeting summaries

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give the Fyxer hub, Slack, Teams, or email the inputs and the exact shape of the mismatch flag list, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

Read-only ask: no approval needed to read the answer, but a human verifies it against the source thread or recording before acting on it.

## Evidence of completion

- The mismatch flag list exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the mismatch flag list were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final mismatch flag list are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): compare HubSpot deal status against meeting agreements and flag mismatches for the owner.

- **Input:** deal list and meeting summaries — concretely, one active matter for Atlas Logistics owned by Priya Nair, last touched Monday 9 March, with one promise outstanding.
- **Run:** the run follows the steps above, beginning: give the Fyxer hub, Slack, Teams, or email the inputs and the exact shape of the mismatch flag list, with one good example if you have it; corrections are made to the instruction itself, not only the output, and the approval gate is encoded in the skill before it is trusted again.
- **Output:** mismatch flag list for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Priya Nair instead of guessed.
- **Human gate:** nothing leaves this run until Priya Nair has checked the output against the source material named under Input.

## Failure modes and recovery

- **Client contexts bleeding together.** Symptom: detail from one client's matter surfaces in another client's summary, draft, or shared space. Recovery: keep one client per space, channel, and thread; check names and attachments against the intended client before anything is shared.
- **Stale status reported as current.** Symptom: the digest repeats last week's position because the newest thread or call was never pulled in. Recovery: date every status claim and pull the most recent source before reporting; flag anything older than the reporting window.
- **Fixing the output, not the instruction.** Symptom: each run is hand-corrected in the same place because the underlying instruction was never updated. Recovery: record every correction as an instruction or scope change, version it with date and owner, and re-run to prove the fix.
- **Stale or wrong input: deal list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The mismatch flag list exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the mismatch flag list were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final mismatch flag list are filed together so the run can be reproduced or audited.
- [ ] Every client named in the output is the intended client, and each status line carries a date and a source.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Client material is visible only to the people named for that client; sharing wider is a separate decision, never a side effect.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "Team privacy boundary"): teammates and admins cannot see your inbox, drafts, categories, or recordings unless shared or invited, so the risk surface is exactly what you share — review membership and revoke promptly.
- Least access for this job: the following are in scope — deal list and meeting summaries — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: read-only ask: no approval needed to read the answer, but a human verifies it against the source thread or recording before acting on it.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Email: labels first, drafts second") documents incoming mail sorted into categories such as To respond, FYI, and Marketing, with reply drafts left in your drafts for your review — Fyxer states it does not send email on your behalf. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Team privacy boundary"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

## Limits and NOT VERIFIED

- Retrieval completeness across old mail and meetings is NOT VERIFIED; absence from an answer is not proof of absence.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

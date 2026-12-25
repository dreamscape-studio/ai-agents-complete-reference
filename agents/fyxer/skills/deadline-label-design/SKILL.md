---
name: fyxer-deadline-label-design
description: Design deadline-driven labels for filing, closing, or renewal dates so urgency is visible in the inbox. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Deadline label design — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Design deadline-driven labels for filing, closing, or renewal dates so urgency is visible in the inbox.

## Inputs

- deadline types
- label preset

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give the Fyxer hub, Slack, Teams, or email the inputs and the exact shape of the deadline label scheme, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

Read-only ask: no approval needed to read the answer, but a human verifies it against the source thread or recording before acting on it.

## Evidence of completion

- The deadline label scheme exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the deadline label scheme were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final deadline label scheme are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — design deadline-driven labels for filing, closing, or renewal dates so urgency is visible in the inbox:

- **Input:** deadline types and label preset — concretely, a week containing a fixed appointment on Monday 7 September, one movable block, and a hard stop at 18:00.
- **Run:** the run follows the steps above, beginning: give the Fyxer hub, Slack, Teams, or email the inputs and the exact shape of the deadline label scheme, with one good example if you have it; corrections are made to the instruction itself, not only the output, and the approval gate is encoded in the skill before it is trusted again.
- **Output:** deadline label scheme, covering the case above, with Ben Hartley named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** nothing leaves this run until Ben Hartley has checked the output against the source material named under Input.

## Failure modes and recovery

- **Double-booking across calendars.** Symptom: an event is placed against one calendar while a conflicting commitment sits on another that was never checked. Recovery: check every calendar the person actually lives by before proposing or confirming a time, and name which ones were checked.
- **Timezone or daylight-saving slip.** Symptom: an invite is correct in one timezone and an hour wrong for the other party after a clock change. Recovery: state the timezone in the invite text itself and re-verify recurring events after each clock change.
- **Fixing the output, not the instruction.** Symptom: each run is hand-corrected in the same place because the underlying instruction was never updated. Recovery: record every correction as an instruction or scope change, version it with date and owner, and re-run to prove the fix.
- **Stale or wrong input: deadline types.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The deadline label scheme exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the deadline label scheme were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final deadline label scheme are filed together so the run can be reproduced or audited.
- [ ] Every created or moved event shows the right day, start, duration, timezone, and attendees when opened in the calendar itself.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Cancelling, declining, or moving other people's events needs your explicit yes; proposing times is not the same as committing them.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "The human send gate"): Fyxer drafts and labels but never sends email on your behalf; keep it that way in your own process, especially where money, deadlines, legal positions, or health data are touched.
- Least access for this job: the following are in scope — deadline types and label preset — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: read-only ask: no approval needed to read the answer, but a human verifies it against the source thread or recording before acting on it.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Email: labels first, drafts second") documents incoming mail sorted into categories such as To respond, FYI, and Marketing, with reply drafts left in your drafts for your review — Fyxer states it does not send email on your behalf. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The human send gate"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

## Limits and NOT VERIFIED

- Retrieval completeness across old mail and meetings is NOT VERIFIED; absence from an answer is not proof of absence.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

---
name: fyxer-scheduling-link-hygiene
description: Audit booking links for buffers, working hours, time zones, and stale meeting types. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Scheduling link hygiene — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Audit booking links for buffers, working hours, time zones, and stale meeting types.

## Inputs

- link list
- calendar rules

## Steps

1. Write the skill as a contract: inputs, steps, scheduling link audit notes, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

A human confirms the final times, time zones, and invitee list before any scheduling link or invitation goes out. Suggested times are drafts, not commitments.

## Evidence of completion

- The scheduling link audit notes exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the scheduling link audit notes were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final scheduling link audit notes are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — audit booking links for buffers, working hours, time zones, and stale meeting types:

- **Input:** link list and calendar rules — concretely, a week containing a fixed appointment on Friday 12 June, one movable block, and a hard stop at 18:00.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, scheduling link audit notes, gate, and evidence; the step that decides quality here is: test it on an awkward case (missing data, conflicting sources) before trusting it.
- **Output:** scheduling link audit notes, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** nothing leaves this run until Jonas Weber has checked the output against the source material named under Input.

## Failure modes and recovery

- **Double-booking across calendars.** Symptom: an event is placed against one calendar while a conflicting commitment sits on another that was never checked. Recovery: check every calendar the person actually lives by before proposing or confirming a time, and name which ones were checked.
- **Timezone or daylight-saving slip.** Symptom: an invite is correct in one timezone and an hour wrong for the other party after a clock change. Recovery: state the timezone in the invite text itself and re-verify recurring events after each clock change.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: link list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The scheduling link audit notes exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the scheduling link audit notes were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final scheduling link audit notes are filed together so the run can be reproduced or audited.
- [ ] Every created or moved event shows the right day, start, duration, timezone, and attendees when opened in the calendar itself.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Cancelling, declining, or moving other people's events needs your explicit yes; proposing times is not the same as committing them.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "The human send gate"): Fyxer drafts and labels but never sends email on your behalf; keep it that way in your own process, especially where money, deadlines, legal positions, or health data are touched.
- Least access for this job: the following are in scope — link list and calendar rules — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: A human confirms the final times, time zones, and invitee list before any scheduling link or invitation goes out.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Scheduling") documents scheduling links synced to your Gmail/Outlook calendar and team scheduling (exact plan gating per sub-feature is NOT VERIFIED). The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The human send gate"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

## Limits and NOT VERIFIED

- Exact plan gating for each scheduling sub-feature is NOT VERIFIED.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

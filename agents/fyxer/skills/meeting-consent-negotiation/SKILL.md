---
name: fyxer-meeting-consent-negotiation
description: Agree notetaker consent wording with a client before the first recorded meeting, including decline handling. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Meeting consent negotiation — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Agree notetaker consent wording with a client before the first recorded meeting, including decline handling.

## Inputs

- client contact
- consent text

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give the Fyxer hub, Slack, Teams, or email the inputs and the exact shape of the agreed consent wording, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

The meeting host confirms participant notification and consent wording before the notetaker joins, and honours any decline or removal request immediately. Recording-consent law varies by place and sector and remains your obligation.

## Evidence of completion

- The agreed consent wording exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the agreed consent wording were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final agreed consent wording are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — agree notetaker consent wording with a client before the first recorded meeting, including decline handling:

- **Input:** client contact and consent text — concretely, a 60-minute call with Ben Hartley at Kite & Co on Friday 12 June, with two decisions expected and one sensitive topic on the agenda.
- **Run:** the run follows the steps above, beginning: give the Fyxer hub, Slack, Teams, or email the inputs and the exact shape of the agreed consent wording, with one good example if you have it; corrections are made to the instruction itself, not only the output, and the approval gate is encoded in the skill before it is trusted again.
- **Output:** agreed consent wording for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Ben Hartley instead of guessed.
- **Human gate:** Ben Hartley reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Consent assumed, not obtained.** Symptom: a participant who never agreed to recording or note-taking discovers it from the summary afterwards. Recovery: notify before the call, honour a decline or removal request immediately and without debate, and record the preference for next time.
- **Action items without owners.** Symptom: the summary lists tasks as 'the team will…' with no named owner or date, so nothing actually moves. Recovery: rewrite every action as owner + verb + date, and send the list back for correction where an owner is guessed.
- **Fixing the output, not the instruction.** Symptom: each run is hand-corrected in the same place because the underlying instruction was never updated. Recovery: record every correction as an instruction or scope change, version it with date and owner, and re-run to prove the fix.
- **Stale or wrong input: client contact.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The agreed consent wording exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the agreed consent wording were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final agreed consent wording are filed together so the run can be reproduced or audited.
- [ ] Each decision and action in the output can be pointed to in the recording or transcript at a named moment.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Recordings, transcripts, and summaries stay private to the named participants until a human deliberately shares them; sensitive agenda items are excluded from shared versions.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "Meeting consent"): participants are notified before the notetaker joins, it does not join if they decline, the host can remove it, and recordings are private by default to the event owner unless shared — recording-consent law still varies by place and sector.
- Least access for this job: the following are in scope — client contact and consent text — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: the meeting host confirms participant notification and consent wording before the notetaker joins, and honours any decline or removal request immediately.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Meetings and follow-ups") documents the notetaker joining Zoom, Google Meet, and Microsoft Teams, with participants notified before it joins and follow-up actions drafted afterwards. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Meeting consent"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

## Limits and NOT VERIFIED

- Exact retention for recordings and transcripts is NOT VERIFIED; some marketing pages describe email-content storage differently from the help centre, which states 12-month copies.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

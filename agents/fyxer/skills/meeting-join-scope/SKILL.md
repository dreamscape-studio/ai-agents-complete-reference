---
name: fyxer-meeting-join-scope
description: Choose all, external-only, hosted-only, or no notetaker joins to match client consent and sensitivity. Use with Fyxer in Gmail or Outlook, Slack, Teams, calendar, and meetings.
---

# Meeting Join Scope



[Fyxer reference](../../README.md) | [skills index](../README.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends. Verify plan features and prices at fyxer.com/pricing.

## Focus
Choose all, external-only, hosted-only, or no notetaker joins to match client consent and sensitivity.

## Steps
1. List recurring sensitive meetings to exclude.
2. Default to hosted-only during the trial.
3. Widen to external only after consent wording is agreed.
4. Audit joined meetings weekly.

## Guardrails
- Keep client context separated: one client per Space and channel.
- Verify dates, numbers, names, and commitments against the source thread or recording before acting.
- Watch credits: sorting 0.2/email, recording 1/minute, chat 20/message, Flow 5/run (2026-12-25 pricing).
- Shared mailboxes are unsupported; each person connects their own Gmail or Outlook.

## Done when
The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.

## Worked example

Worked example (invented data, real shape of the job): choose all, external-only, hosted-only, or no notetaker joins to match client consent and sensitivity.

- **Input:** the calendar event with its participant list, the consent wording agreed with regular participants, and where notes may and may not be shared — concretely, a 30-minute call with Ben Hartley at Atlas Logistics on Monday 9 March, with two decisions expected and one sensitive topic on the agenda.
- **Run:** the run follows the steps above, beginning: list recurring sensitive meetings to exclude; the step that decides quality here is: audit joined meetings weekly.
- **Output:** the finished result of meeting join scope, covering the case above, with Ben Hartley named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** nothing leaves this run until Ben Hartley has checked the output against the source material named under Input.

## Failure modes and recovery

- **Consent assumed, not obtained.** Symptom: a participant who never agreed to recording or note-taking discovers it from the summary afterwards. Recovery: notify before the call, honour a decline or removal request immediately and without debate, and record the preference for next time.
- **Action items without owners.** Symptom: the summary lists tasks as 'the team will…' with no named owner or date, so nothing actually moves. Recovery: rewrite every action as owner + verb + date, and send the list back for correction where an owner is guessed.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "widen to external only after consent wording is agreed" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: the calendar event with its participant list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.
- [ ] Each decision and action in the output can be pointed to in the recording or transcript at a named moment.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Recordings, transcripts, and summaries stay private to the named participants until a human deliberately shares them; sensitive agenda items are excluded from shared versions.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "Meeting consent"): participants are notified before the notetaker joins, it does not join if they decline, the host can remove it, and recordings are private by default to the event owner unless shared — recording-consent law still varies by place and sector.
- Least access for this job: the following are in scope — the calendar event with its participant list, the consent wording agreed with regular participants, and where notes may and may not be shared — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: verify dates, numbers, names, and commitments against the source thread or recording before acting.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Meetings and follow-ups") documents the notetaker joining Zoom, Google Meet, and Microsoft Teams, with participants notified before it joins and follow-up actions drafted afterwards. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Meeting consent"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

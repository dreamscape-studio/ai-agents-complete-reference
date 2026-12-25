---
name: fyxer-executive-assistant-pairing
description: Split work between Fyxer and a human executive assistant without double-handling. Use with Fyxer in Gmail or Outlook, Slack, Teams, calendar, and meetings.
---

# Executive Assistant Pairing



[Fyxer reference](../../README.md) | [skills index](../README.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends. Verify plan features and prices at fyxer.com/pricing.

## Focus
Split work between Fyxer and a human executive assistant without double-handling.

## Steps
1. Fyxer labels and drafts, EA owns judgement calls.
2. Agree who clears the follow-up list daily.
3. Share Spaces, not mailbox passwords.
4. Review misses together weekly.

## Guardrails
- Keep client context separated: one client per Space and channel.
- Verify dates, numbers, names, and commitments against the source thread or recording before acting.
- Watch credits: sorting 0.2/email, recording 1/minute, chat 20/message, Flow 5/run (2026-12-25 pricing).
- Shared mailboxes are unsupported; each person connects their own Gmail or Outlook.

## Done when
The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.

## Worked example

One concrete run, with invented data, of the job above — split work between Fyxer and a human executive assistant without double-handling:

- **Input:** the source material this skill operates on, named explicitly in the brief, the owner of the result, and the approval boundary decided before the run — concretely, a 30-minute call with Ben Hartley at Bluepeak Studio on Friday 12 June, with two decisions expected and one sensitive topic on the agenda.
- **Run:** the run follows the steps above, beginning: fyxer labels and drafts, EA owns judgement calls; the step that decides quality here is: review misses together weekly.
- **Output:** the finished result of executive assistant pairing, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** Ben Hartley reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Consent assumed, not obtained.** Symptom: a participant who never agreed to recording or note-taking discovers it from the summary afterwards. Recovery: notify before the call, honour a decline or removal request immediately and without debate, and record the preference for next time.
- **Action items without owners.** Symptom: the summary lists tasks as 'the team will…' with no named owner or date, so nothing actually moves. Recovery: rewrite every action as owner + verb + date, and send the list back for correction where an owner is guessed.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "share Spaces, not mailbox passwords" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: the source material this skill operates on, named explicitly in the brief.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.
- [ ] Each decision and action in the output can be pointed to in the recording or transcript at a named moment.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Recordings, transcripts, and summaries stay private to the named participants until a human deliberately shares them; sensitive agenda items are excluded from shared versions.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "Meeting consent"): participants are notified before the notetaker joins, it does not join if they decline, the host can remove it, and recordings are private by default to the event owner unless shared — recording-consent law still varies by place and sector.
- Least access for this job: the following are in scope — the source material this skill operates on, named explicitly in the brief, the owner of the result, and the approval boundary decided before the run — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: verify dates, numbers, names, and commitments against the source thread or recording before acting.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Email: labels first, drafts second") documents incoming mail sorted into categories such as To respond, FYI, and Marketing, with reply drafts left in your drafts for your review — Fyxer states it does not send email on your behalf. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Meeting consent"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

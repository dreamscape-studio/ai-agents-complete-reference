---
name: fyxer-calendar-briefing-prep
description: Prepare each calendar day from Fyxer briefings, meeting prep, and follow-ups so no client commitment is missed. Use with Fyxer in Gmail or Outlook, Slack, Teams, calendar, and meetings.
---

# Calendar Briefing Prep — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends. Verify plan features and prices at fyxer.com/pricing.

## Focus
Turn the daily dashboard briefing and calendar into a prepared day: meetings with prep lines, consent checks, and follow-ups due.

## Steps
1. Read the daily briefing before opening the inbox.
2. For each meeting, ask Fyxer for last agreements and open promises, batched into one chat message.
3. Confirm notetaker join scope and client consent for external calls.
4. Pick three follow-ups due today and assign owners for shared items.

## Guardrails
- Keep client context separated: one client per Space and channel.
- Verify dates, numbers, names, and commitments against the source thread or recording before acting.
- Watch credits: sorting 0.2/email, recording 1/minute, chat 20/message, Flow 5/run (2026-12-25 pricing).
- Shared mailboxes are unsupported; each person connects their own Gmail or Outlook.

## Done when
Every meeting today has a prep line and consent status, and due follow-ups have named owners.

## Worked example

Invented example, using this skill exactly as written — turn the daily dashboard briefing and calendar into a prepared day: meetings with prep lines, consent checks, and follow-ups due:

- **Input:** the calendars that must be checked before proposing times, the fixed commitments that cannot move, and the timezone every party is in — concretely, a week containing a fixed appointment on Friday 12 June, one movable block, and a hard stop at 18:00.
- **Run:** the run follows the steps above, beginning: read the daily briefing before opening the inbox; the step that decides quality here is: for each meeting, ask Fyxer for last agreements and open promises, batched into one chat message.
- **Output:** the finished result of calendar briefing prep, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** nothing leaves this run until Jonas Weber has checked the output against the source material named under Input.

## Failure modes and recovery

- **Double-booking across calendars.** Symptom: an event is placed against one calendar while a conflicting commitment sits on another that was never checked. Recovery: check every calendar the person actually lives by before proposing or confirming a time, and name which ones were checked.
- **Timezone or daylight-saving slip.** Symptom: an invite is correct in one timezone and an hour wrong for the other party after a clock change. Recovery: state the timezone in the invite text itself and re-verify recurring events after each clock change.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "confirm notetaker join scope and client consent for external calls" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: the calendars that must be checked before proposing times.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] Every meeting today has a prep line and consent status, and due follow-ups have named owners.
- [ ] Every created or moved event shows the right day, start, duration, timezone, and attendees when opened in the calendar itself.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Cancelling, declining, or moving other people's events needs your explicit yes; proposing times is not the same as committing them.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "The human send gate"): Fyxer drafts and labels but never sends email on your behalf; keep it that way in your own process, especially where money, deadlines, legal positions, or health data are touched.
- Least access for this job: the following are in scope — the calendars that must be checked before proposing times, the fixed commitments that cannot move, and the timezone every party is in — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: verify dates, numbers, names, and commitments against the source thread or recording before acting.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Scheduling") documents scheduling links synced to your Gmail/Outlook calendar and team scheduling (exact plan gating per sub-feature is NOT VERIFIED). The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The human send gate"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

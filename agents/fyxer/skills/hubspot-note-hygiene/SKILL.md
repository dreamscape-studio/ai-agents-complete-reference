---
name: fyxer-hubspot-note-hygiene
description: Keep meeting summaries and decisions Fyxer logs to HubSpot accurate and attached to the right record. Use with Fyxer in Gmail or Outlook, Slack, Teams, calendar, and meetings.
---

# Hubspot Note Hygiene



[Fyxer reference](../../README.md) | [skills index](../README.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends. Verify plan features and prices at fyxer.com/pricing.

## Focus
Keep meeting summaries and decisions Fyxer logs to HubSpot accurate and attached to the right record.

## Steps
1. Check the matched contact deal or company.
2. Correct wrong matches the same day.
3. Remove sensitive asides before they sync widely.
4. Confirm follow-ups have owners in both places.

## Guardrails
- Keep client context separated: one client per Space and channel.
- Verify dates, numbers, names, and commitments against the source thread or recording before acting.
- Watch credits: sorting 0.2/email, recording 1/minute, chat 20/message, Flow 5/run (2026-12-25 pricing).
- Shared mailboxes are unsupported; each person connects their own Gmail or Outlook.

## Done when
The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.

## Worked example

One concrete run, with invented data, of the job above — keep meeting summaries and decisions Fyxer logs to HubSpot accurate and attached to the right record:

- **Input:** the named client's threads, meetings, and open promises, the list of people allowed to see this client's material, and the date of the most recent contact — concretely, one active matter for Kite & Co owned by Amara Haddad, last touched Monday 7 September, with one promise outstanding.
- **Run:** the run follows the steps above, beginning: check the matched contact deal or company; the step that decides quality here is: remove sensitive asides before they sync widely.
- **Output:** the finished result of hubspot note hygiene, covering the case above, with Amara Haddad named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** nothing leaves this run until Amara Haddad has checked the output against the source material named under Input.

## Failure modes and recovery

- **Client contexts bleeding together.** Symptom: detail from one client's matter surfaces in another client's summary, draft, or shared space. Recovery: keep one client per space, channel, and thread; check names and attachments against the intended client before anything is shared.
- **Stale status reported as current.** Symptom: the digest repeats last week's position because the newest thread or call was never pulled in. Recovery: date every status claim and pull the most recent source before reporting; flag anything older than the reporting window.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "remove sensitive asides before they sync widely" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: the named client's threads, meetings, and open promises.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The output is reviewed by a named human, owners and dates are explicit, and anything shared is visible only to the right people.
- [ ] Every client named in the output is the intended client, and each status line carries a date and a source.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Client material is visible only to the people named for that client; sharing wider is a separate decision, never a side effect.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "Team privacy boundary"): teammates and admins cannot see your inbox, drafts, categories, or recordings unless shared or invited, so the risk surface is exactly what you share — review membership and revoke promptly.
- Least access for this job: the following are in scope — the named client's threads, meetings, and open promises, the list of people allowed to see this client's material, and the date of the most recent contact — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: verify dates, numbers, names, and commitments against the source thread or recording before acting.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Email: labels first, drafts second") documents incoming mail sorted into categories such as To respond, FYI, and Marketing, with reply drafts left in your drafts for your review — Fyxer states it does not send email on your behalf. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Team privacy boundary"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

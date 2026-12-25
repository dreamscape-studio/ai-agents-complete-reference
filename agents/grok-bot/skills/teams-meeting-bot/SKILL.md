---
name: teams-meeting-bot
description: Prepare briefs and follow-ups around Teams meetings without overstepping.
---

# Microsoft Teams meeting Bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Prepare briefs and follow-ups around Teams meetings without overstepping. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Meeting series; document locations; action-item format

## Procedure

1. Ask for pre-reads and open actions before each meeting
2. Draft minutes and action items after, held for your edit
3. Never let it commit you to dates in chat without approval
4. Store finals in the shared folder with the meeting date

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Edited minutes with owners and dates. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Worked example

Invented example, using this skill exactly as written — prepare briefs and follow-ups around Teams meetings without overstepping:

- **Input:** meeting series, document locations, and action-item format — concretely, a 30-minute call with Amara Haddad at Kite & Co on Tuesday 14 April, with two decisions expected and one sensitive topic on the agenda.
- **Run:** the run follows the steps above, beginning: ask for pre-reads and open actions before each meeting; the step that decides quality here is: store finals in the shared folder with the meeting date.
- **Output:** the finished result of microsoft teams meeting bot, covering the case above, with Amara Haddad named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** Amara Haddad approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Consent assumed, not obtained.** Symptom: a participant who never agreed to recording or note-taking discovers it from the summary afterwards. Recovery: notify before the call, honour a decline or removal request immediately and without debate, and record the preference for next time.
- **Action items without owners.** Symptom: the summary lists tasks as 'the team will…' with no named owner or date, so nothing actually moves. Recovery: rewrite every action as owner + verb + date, and send the list back for correction where an owner is guessed.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "never let it commit you to dates in chat without approval" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: meeting series.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] Edited minutes with owners and dates.
- [ ] Each decision and action in the output can be pointed to in the recording or transcript at a named moment.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Recordings, transcripts, and summaries stay private to the named participants until a human deliberately shares them; sensitive agenda items are excluded from shared versions.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for sending, spending, booking, deleting, and account changes, remembering that separate Bots are not a security boundary because they share one computer.
- Least access for this job: the following are in scope — meeting series, document locations, and action-item format — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents Team Bots for shared work, distinct from personal Bots on the shared computer. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Failure mode to watch

Draft minutes sent unedited can invent commitments.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)

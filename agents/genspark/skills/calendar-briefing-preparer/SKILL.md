---
name: genspark-calendar-briefing-preparer
description: Prepare a calendar briefing with conflicts, travel time, and prep notes. Use with Genspark via Super Agent or the named Genspark tool.
---

# Calendar briefing preparer — Genspark

[Genspark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Prepare a calendar briefing with conflicts, travel time, and prep notes.

## Inputs

- calendar list
- day window

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give Super Agent or the named Genspark tool the inputs and the exact shape of the calendar briefing document, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

A human confirms dates, time zones, and attendees before calendar invites or scheduled automations go live; long jobs can run up to 2 hours and continue after the tab closes.

## Evidence of completion

- The calendar briefing document exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the calendar briefing document were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final calendar briefing document are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): prepare a calendar briefing with conflicts, travel time, and prep notes.

- **Input:** calendar list and day window — concretely, a week containing a fixed appointment on Friday 12 June, one movable block, and a hard stop at 18:00.
- **Run:** the run follows the steps above, beginning: give Super Agent or the named Genspark tool the inputs and the exact shape of the calendar briefing document, with one good example if you have it; corrections are made to the instruction itself, not only the output, and the approval gate is encoded in the skill before it is trusted again.
- **Output:** calendar briefing document, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** nothing leaves this run until David Chen has checked the output against the source material named under Input.

## Failure modes and recovery

- **Double-booking across calendars.** Symptom: an event is placed against one calendar while a conflicting commitment sits on another that was never checked. Recovery: check every calendar the person actually lives by before proposing or confirming a time, and name which ones were checked.
- **Timezone or daylight-saving slip.** Symptom: an invite is correct in one timezone and an hour wrong for the other party after a clock change. Recovery: state the timezone in the invite text itself and re-verify recurring events after each clock change.
- **Fixing the output, not the instruction.** Symptom: each run is hand-corrected in the same place because the underlying instruction was never updated. Recovery: record every correction as an instruction or scope change, version it with date and owner, and re-run to prove the fix.
- **Stale or wrong input: calendar list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Credit burn on a long run.** Symptom: a Super Agent job keeps regenerating volume instead of the agreed artefact and consumes the credit ceiling quietly. Recovery: require a checkpoint outline before the full run, state the credit ceiling in the brief, and stop a run that is producing volume rather than the artefact.

## Verification checklist

- [ ] The calendar briefing document exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the calendar briefing document were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final calendar briefing document are filed together so the run can be reproduced or audited.
- [ ] Every created or moved event shows the right day, start, duration, timezone, and attendees when opened in the calendar itself.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Cancelling, declining, or moving other people's events needs your explicit yes; proposing times is not the same as committing them.
- Genspark boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for spending, sending in your name, booking, and account changes, plus least-privilege connections and no secrets in chat.
- Least access for this job: the following are in scope — calendar list and day window — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: A human confirms dates, time zones, and attendees before calendar invites or scheduled automations go live; long jobs can run up to 2 hours and continue after the tab closes.

## Capability basis

This skill rests on documented Genspark capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents Super Agent multi-step jobs of up to two hours that continue after the tab closes, with a per-project cloud computer in New mode. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: team pricing and credit allowances conflicted across official pages and are NOT VERIFIED here — in-product pricing wins over this page.

## Limits and NOT VERIFIED

- Automation trigger reliability and missed-run behaviour are NOT VERIFIED here; keep a manual fallback for dated work.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

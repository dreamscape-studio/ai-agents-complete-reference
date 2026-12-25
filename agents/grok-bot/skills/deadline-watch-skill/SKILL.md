---
name: grok-bot-deadline-watch-skill
description: Watch deadlines and remind owners with missing inputs named. Use with Grok Bot via the named Bot.
---

# Deadline watch skill — Grok Bot

[Grok Bot reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Watch deadlines and remind owners with missing inputs named.

## Inputs

- deadline register
- owners

## Steps

1. Write the skill as a contract: inputs, steps, deadline alert notes, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

A human confirms routine timing, time zone, and stop conditions before a background routine goes live; dry-run it once with approvals on.

## Evidence of completion

- The deadline alert notes exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the deadline alert notes were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final deadline alert notes are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): watch deadlines and remind owners with missing inputs named.

- **Input:** deadline register and owners — concretely, a week containing a fixed appointment on Monday 7 September, one movable block, and a hard stop at 18:00.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, deadline alert notes, gate, and evidence; the step that decides quality here is: keep it narrow; a skill that does everything routes badly and reviews worse.
- **Output:** deadline alert notes, covering the case above, with Jonas Weber named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** Jonas Weber reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Double-booking across calendars.** Symptom: an event is placed against one calendar while a conflicting commitment sits on another that was never checked. Recovery: check every calendar the person actually lives by before proposing or confirming a time, and name which ones were checked.
- **Timezone or daylight-saving slip.** Symptom: an invite is correct in one timezone and an hour wrong for the other party after a clock change. Recovery: state the timezone in the invite text itself and re-verify recurring events after each clock change.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: deadline register.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] The deadline alert notes exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the deadline alert notes were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final deadline alert notes are filed together so the run can be reproduced or audited.
- [ ] Every created or moved event shows the right day, start, duration, timezone, and attendees when opened in the calendar itself.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Cancelling, declining, or moving other people's events needs your explicit yes; proposing times is not the same as committing them.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for sending, spending, booking, deleting, and account changes, remembering that separate Bots are not a security boundary because they share one computer.
- Least access for this job: the following are in scope — deadline register and owners — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: A human confirms routine timing, time zone, and stop conditions before a background routine goes live; dry-run it once with approvals on.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents background turns and routines, drawing on the shared weekly usage pool. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Limits and NOT VERIFIED

- Routine reliability while devices are closed is a vendor claim; missed or duplicated runs must be checked in the routine history.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.

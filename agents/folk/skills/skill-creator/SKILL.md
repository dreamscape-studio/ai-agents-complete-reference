---
name: skill-creator
description: "Skill Creator skill."
---

# Skill creator skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Ask Folk to make a custom skill for a repeated job.

## Folk-specific setup

Describe trigger, inputs, cadence, output format, approvals, and stop rule; test for a week before sharing.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Shared skills go through safety checks; review data access before publishing.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Work this document task: ask Folk to make a custom skill for a repeated job. Keep the original untouched, show me the draft or extracted result with its source, and wait for my yes before sending, filing, or overwriting anything. Needed by Thursday 25 March, before 17:00."

**Run.** For ask Folk to make a custom skill for a repeated job, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the draft/output file plus a note of source version, what changed, and where the original still lives, tied to this job (ask Folk to make a custom skill for a repeated job), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Shared skills go through safety checks; review data access before publishing — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Sending/filing goes to the wrong recipient or folder, exposing the document beyond its audience.** Recovery: Confirm exact recipient/folder and sharing settings on the final artifact before the send, not from memory.
- **Options are ranked on criteria you never stated, so the 'best' pick optimises the wrong thing.** Recovery: State criteria and weights up front and have the ranking show its scoring against them.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in skill creator, that means 'ask Folk to make a custom skill for a repeated job' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm sharing permissions on the final file match the intended audience exactly.
- [ ] Diff or spot-check the output against the source, especially numbers, names, and dates.
- [ ] Evidence for skill creator is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for skill creator were confirmed before starting, in particular: Describe trigger, inputs, cadence, output format, approvals, and stop rule; test for a week before sharing.
- [ ] The approval gate held: nothing in skill creator was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Originals are never overwritten by an agent draft; work on copies and keep your own export of anything important.
- Faxing, emailing, or submitting a document is an external action requiring your yes on the exact final version.
- Retention: documents the agent created for you are exported to your own storage on a schedule.
- Folk-specific, applied to skill creator: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Sponsored or affiliate content is labelled as such and never counted as independent evidence.

## Capability grounding

For skill creator (ask Folk to make a custom skill for a repeated job), this skill rests on documented Folk capability: skills as add-ons for a specific job (the FAQ names a morning brief, a price watch and a study routine), browsable in a gallery or made on request, some with their own small app (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.

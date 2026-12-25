---
name: notes-to-quiz
description: "Notes To Quiz skill."
---

# Notes to quiz skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Convert notes into questions asked one at a time.

## Folk-specific setup

Paste or upload notes, set question count/difficulty, require waiting for answers and citing note sections.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Check answers against notes; generated quizzes can contain errors.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Work this document task: convert notes into questions asked one at a time. Keep the original untouched, show me the draft or extracted result with its source, and wait for my yes before sending, filing, or overwriting anything. Needed by Thursday 23 September, before 19:00."

**Run.** For convert notes into questions asked one at a time, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back the draft/output file plus a note of source version, what changed, and where the original still lives, tied to this job (convert notes into questions asked one at a time), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Check answers against notes; generated quizzes can contain errors — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A summary drops a clause, number, or deadline that changes the meaning.** Recovery: Spot-check every number, date, and obligation in the summary against the source text.
- **Generated quiz material drifts from the actual syllabus or source notes.** Recovery: Ground questions in your own notes/materials and flag anything generated beyond them as unverified.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in notes to quiz, that means 'convert notes into questions asked one at a time' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm the delivered file opens, is the final version, and sits where the recipient will actually find it.
- [ ] Confirm sharing permissions on the final file match the intended audience exactly.
- [ ] Evidence for notes to quiz is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for notes to quiz were confirmed before starting, in particular: Paste or upload notes, set question count/difficulty, require waiting for answers and citing note sections.
- [ ] The approval gate held: nothing in notes to quiz was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Faxing, emailing, or submitting a document is an external action requiring your yes on the exact final version.
- Retention: documents the agent created for you are exported to your own storage on a schedule.
- Documents containing IDs, financial, health, or children's details get minimum-necessary sharing and named recipients only.
- Folk-specific, applied to notes to quiz: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Study data stays minimum-necessary; do not paste other students' work or private details into shared threads.

## Capability grounding

For notes to quiz (convert notes into questions asked one at a time), this skill rests on documented Folk capability: practical help such as turning notes into a quiz, finding an item in a screenshot, setting a reminder, looking something up, and inbox help; terms describe browsing, tools, connected services you authorise, writing code, scheduling work and remembering context (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.

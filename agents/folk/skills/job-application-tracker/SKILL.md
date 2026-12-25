---
name: job-application-tracker
description: "Job Application Tracker skill."
---

# Job application tracker skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Track applications, deadlines, and follow-up nudges.

## Folk-specific setup

Log company, role, date, stage, next action; set weekly review and follow-up templates.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Do not fabricate experience; verify every claim on applications.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Research this for me: track applications, deadlines, and follow-up nudges. Rank options against my stated criteria, cite the source page for every claim that matters, and flag anything you could not verify. Report by Sunday 28 March at 14:45; buy/book nothing."

**Run.** For track applications, deadlines, and follow-up nudges, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a short ranked list where each option carries its source link, the criteria it meets, and its known unknowns, tied to this job (track applications, deadlines, and follow-up nudges), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Do not fabricate experience; verify every claim on applications — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Options are ranked on criteria you never stated, so the 'best' pick optimises the wrong thing.** Recovery: State criteria and weights up front and have the ranking show its scoring against them.
- **A confident summary rests on a stale page, a sponsored listing, or a review of a different model/variant.** Recovery: Require source links with dates, separate sponsored from organic results, and re-check the decisive spec on the maker's page.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in job application tracker, that means 'track applications, deadlines, and follow-up nudges' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm at least one source is the maker/provider itself, not only reviews or listings.
- [ ] Open the top option's source yourself and confirm price/spec/terms still match the report.
- [ ] Evidence for job application tracker is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for job application tracker were confirmed before starting, in particular: Log company, role, date, stage, next action; set weekly review and follow-up templates.
- [ ] The approval gate held: nothing in job application tracker was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Comparison criteria are written before results arrive, so the shortlist cannot quietly redefine 'best'.
- Research is read-only: no purchase, booking, application, or sign-up follows from a shortlist without your separate yes.
- Sponsored or affiliate content is labelled as such and never counted as independent evidence.
- Folk-specific, applied to job application tracker: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.

## Capability grounding

For job application tracker (track applications, deadlines, and follow-up nudges), this skill rests on documented Folk capability: practical help and agent actions under the terms (browse, use tools, connect authorised services, schedule, remember), with optional Plaid bank link described as read-only balances/transactions that cannot move money, and a Google read-only option where Folk can see but never send, edit or delete (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.

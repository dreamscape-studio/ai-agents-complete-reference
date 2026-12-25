---
name: package-tracker
description: "Package Tracker skill."
---

# Package tracker skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Watch deliveries and text only on meaningful status changes.

## Folk-specific setup

Give carrier/tracking details you choose to share, alert states, and stop-on-delivered rule.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Tracking numbers are sensitive; share the minimum and delete after delivery.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Research this for me: watch deliveries and text only on meaningful status changes. Rank options against my stated criteria, cite the source page for every claim that matters, and flag anything you could not verify. Report by Thursday 11 March, before 18:00; buy/book nothing."

**Run.** For watch deliveries and text only on meaningful status changes, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a short ranked list where each option carries its source link, the criteria it meets, and its known unknowns, tied to this job (watch deliveries and text only on meaningful status changes), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Tracking numbers are sensitive; share the minimum and delete after delivery — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **A confident summary rests on a stale page, a sponsored listing, or a review of a different model/variant.** Recovery: Require source links with dates, separate sponsored from organic results, and re-check the decisive spec on the maker's page.
- **Alert fatigue: minor changes fire so often that the one important alert is ignored.** Recovery: Raise the threshold, batch minor changes into a digest, and review alert volume after the first week.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in package tracker, that means 'watch deliveries and text only on meaningful status changes' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Open the top option's source yourself and confirm price/spec/terms still match the report.
- [ ] Check every NOT VERIFIED flag is either resolved from an official source or accepted knowingly.
- [ ] Evidence for package tracker is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for package tracker were confirmed before starting, in particular: Give carrier/tracking details you choose to share, alert states, and stop-on-delivered rule.
- [ ] The approval gate held: nothing in package tracker was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Personal details are not submitted to 'check eligibility' during research; that is a consequential action, not a lookup.
- Comparison criteria are written before results arrive, so the shortlist cannot quietly redefine 'best'.
- Research is read-only: no purchase, booking, application, or sign-up follows from a shortlist without your separate yes.
- Folk-specific, applied to package tracker: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- A watcher observes; it does not act. Any send/book/buy triggered by an alert still needs your explicit yes.

## Capability grounding

For package tracker (watch deliveries and text only on meaningful status changes), this skill rests on documented Folk capability: flight and price tracking, restaurant booking, meeting notes, email drafting with approval before sending, subscription and money watching, group-plan coordination, and code changes with pull requests, as reported earlier in 2026 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). That capability was reported earlier in 2026 and is NOT VERIFIED for a new Folk account today; test 'watch deliveries and text only on meaningful status changes' with a low-stakes run before relying on it.

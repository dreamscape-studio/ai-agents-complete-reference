---
name: apartment-watch
description: "Apartment Watch skill."
---

# Apartment watch skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Monitor listings matching budget, area, and must-haves.

## Folk-specific setup

Give areas, rent ceiling, rooms, move-in window, and alert threshold; ask for new matches only.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Listing scams are common; never wire deposits without verification.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Research this for me: monitor listings matching budget, area, and must-haves. Rank options against my stated criteria, cite the source page for every claim that matters, and flag anything you could not verify. Report by Friday 25 June evening; buy/book nothing."

**Run.** For monitor listings matching budget, area, and must-haves, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a short ranked list where each option carries its source link, the criteria it meets, and its known unknowns, tied to this job (monitor listings matching budget, area, and must-haves), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Listing scams are common; never wire deposits without verification — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Fine print (renewal, eligibility, exclusions) contradicts the headline claim and is only found after committing.** Recovery: Read the terms section that governs money and cancellation before any yes; quote the clause, not a paraphrase.
- **The watcher silently stops (login expired, page changed, quota hit) and silence is read as 'nothing changed'.** Recovery: Require a heartbeat or expiry report; treat missing reports as unknown and re-test the watch with a known change.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in apartment watch, that means 'monitor listings matching budget, area, and must-haves' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Check every NOT VERIFIED flag is either resolved from an official source or accepted knowingly.
- [ ] Confirm at least one source is the maker/provider itself, not only reviews or listings.
- [ ] Evidence for apartment watch is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for apartment watch were confirmed before starting, in particular: Give areas, rent ceiling, rooms, move-in window, and alert threshold; ask for new matches only.
- [ ] The approval gate held: nothing in apartment watch was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Sponsored or affiliate content is labelled as such and never counted as independent evidence.
- Prices and availability from research are re-checked at decision time; a report is a snapshot, not a quote.
- Personal details are not submitted to 'check eligibility' during research; that is a consequential action, not a lookup.
- Folk-specific, applied to apartment watch: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Monitoring a person, inbox, or account you do not own needs a lawful, consented basis; otherwise do not set it up.

## Capability grounding

For apartment watch (monitor listings matching budget, area, and must-haves), this skill rests on documented Folk capability: practical help and agent actions under the terms (browse, use tools, connect authorised services, schedule, remember), with optional Plaid bank link described as read-only balances/transactions that cannot move money, and a Google read-only option where Folk can see but never send, edit or delete (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). Documented capability is a vendor claim, not independently tested performance in this reference. NOT VERIFIED: exact daily quotas, watcher and call allowances, the current skills catalogue, and availability today of earlier-reported assistant features.

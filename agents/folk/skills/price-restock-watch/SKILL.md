---
name: price-restock-watch
description: "Price Restock Watch skill."
---

# Price and restock watch skill

[Folk reference](../../README.md) | [skills index](../README.md)

> Unofficial, original guidance for Folk, checked 2026-12-25. Confirm current
> features and limits in your own account; anything unconfirmed is NOT VERIFIED.

## Use

Get one text when a named product drops below a threshold or returns to stock.

## Folk-specific setup

Give Folk the exact item/link, numeric threshold, check cadence, expiry, and alert-once rule; state a budget ceiling separately from buying approval.

## Workflow

Worked structure:
1. State the job and constraints in one message.
2. Confirm cadence/threshold, quiet hours, expiry, and approval rule.
3. Run seven days, correcting errors in thread.
4. Review memory, permissions, and value; keep, tune, or delete.

## Guardrails

Price alerts are not purchase approval; require a fresh yes with total cost.

- Keep approvals explicit for anything that sends, books, buys, or shares.
- Set quiet hours and a stop/pause rule for every proactive behaviour.
- Review memory and connected-app permissions after the first week.

## Worked example

**Input.** You message Folk: "Research this for me: get one text when a named product drops below a threshold or returns to stock. Rank options against my stated criteria, cite the source page for every claim that matters, and flag anything you could not verify. Report by Friday 11 June, before 20:00; buy/book nothing."

**Run.** For get one text when a named product drops below a threshold or returns to stock, Folk works the skill in order: (1) Confirm cadence/threshold, quiet hours, expiry, and approval rule; (2) Run seven days, correcting errors in thread; (3) Review memory, permissions, and value; keep, tune, or delete. Anything consequential pauses for your yes on the exact details, not a summary of them.

**Output.** You get back a short ranked list where each option carries its source link, the criteria it meets, and its known unknowns, tied to this job (get one text when a named product drops below a threshold or returns to stock), plus a plain statement of anything still open. That matches this skill's evidence bar: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.

## Failure modes and recovery

- **Price alerts are not purchase approval; require a fresh yes with total cost — the guardrail this skill is built around, ignored under time pressure.** Recovery: Restate the guardrail as a hard constraint in the brief and check it explicitly before closing the job; if it was breached, undo or disclose before proceeding.
- **Options are ranked on criteria you never stated, so the 'best' pick optimises the wrong thing.** Recovery: State criteria and weights up front and have the ranking show its scoring against them.
- **Proactive messages arrive inside quiet hours or after a stop request.** Recovery: Restate quiet hours and the stop word in-thread, pause the routine, and check channel settings before resuming.
- **A proactive message lands outside the agreed window, or a detail from one character chat resurfaces in another, because memory is shared across characters — in price and restock watch, that means 'get one text when a named product drops below a threshold or returns to stock' looks finished when it is not.** Recovery: Restate quiet hours and the stop word in the same thread, audit what Folk remembers about the topic, and erase anything you would not want referenced in a group or character chat.

## Verification checklist

- [ ] Confirm at least one source is the maker/provider itself, not only reviews or listings.
- [ ] Open the top option's source yourself and confirm price/spec/terms still match the report.
- [ ] Evidence for price and restock watch is present and checked at the source: The final step is visibly complete — Review memory, permissions, and value; keep, tune, or delete — checked at the source, not from Folk's summary.
- [ ] Inputs for price and restock watch were confirmed before starting, in particular: Give Folk the exact item/link, numeric threshold, check cadence, expiry, and alert-once rule; state a budget ceiling separately from buying approval.
- [ ] The approval gate held: nothing in price and restock watch was sent, booked, bought, or widened without your yes on exact details.

## Safety boundaries

- Comparison criteria are written before results arrive, so the shortlist cannot quietly redefine 'best'.
- Research is read-only: no purchase, booking, application, or sign-up follows from a shortlist without your separate yes.
- Sponsored or affiliate content is labelled as such and never counted as independent evidence.
- Folk-specific, applied to price and restock watch: Characters share your one memory, so nothing told to one character is private from another; Folk is not a therapist and not professional advice per the FAQ/terms.
- Every proactive behaviour carries an expiry and a stop rule from day one, not after it becomes noise.

## Capability grounding

For price and restock watch (get one text when a named product drops below a threshold or returns to stock), this skill rests on documented Folk capability: flight and price tracking, restaurant booking, meeting notes, email drafting with approval before sending, subscription and money watching, group-plan coordination, and code changes with pull requests, as reported earlier in 2026 (see [Capabilities](../../capabilities.md) and [Safety and privacy](../../safety-and-privacy.md)). That capability was reported earlier in 2026 and is NOT VERIFIED for a new Folk account today; test 'get one text when a named product drops below a threshold or returns to stock' with a low-stakes run before relying on it.

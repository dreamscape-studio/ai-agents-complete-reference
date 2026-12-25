---
name: travel-research-bot
description: Research trips with prices and terms, stopping before any booking.
---

# Travel research Bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Research trips with prices and terms, stopping before any booking. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Dates; budget; travellers; must-haves

## Procedure

1. Require total price including fees and cancellation terms per option
2. Ask for source links and the time prices were checked
3. Recommend one option with reasons
4. Book nothing without allow once on the exact itinerary

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Option table with totals, terms, and check time. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Worked example

One concrete run, with invented data, of the job above — research trips with prices and terms, stopping before any booking:

- **Input:** dates, budget, travellers, and must-haves — concretely, a trip for Ben Hartley departing Friday 12 June, a hard ceiling of $1023, and one non-negotiable arrival time.
- **Run:** the run follows the steps above, beginning: require total price including fees and cancellation terms per option; the step that decides quality here is: ask for source links and the time prices were checked.
- **Output:** the finished result of travel research bot, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** Ben Hartley approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Stale price presented as current.** Symptom: a fare or room rate seen hours earlier is reported as if still bookable, and it has since risen or sold out. Recovery: timestamp every price, re-check before recommending action, and label anything not re-checked as stale.
- **Right price, wrong constraints.** Symptom: the cheapest option lands after the deadline, at the wrong airport, or with a baggage rule the traveller cannot meet. Recovery: filter on the stated constraints first and rank by price only inside the surviving set.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "recommend one option with reasons" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: dates.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] Option table with totals, terms, and check time.
- [ ] Dates, airports or addresses, and the total including taxes and fees are read back from the source page, not the alert text.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Watching and alerting never becomes booking: no fare hold, reservation, or card entry happens without a separate explicit confirmation from you.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for sending, spending, booking, deleting, and account changes, remembering that separate Bots are not a security boundary because they share one computer.
- Least access for this job: the following are in scope — dates, budget, and travellers — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents named Bots working from one persistent shared cloud computer, with approval prompts and a shared weekly usage pool. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Failure mode to watch

Prices move; a researched fare is not a held fare.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)

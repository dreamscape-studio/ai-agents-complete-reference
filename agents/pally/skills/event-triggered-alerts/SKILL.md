---
name: pally-event-triggered-alerts
description: Use event-triggered alerts for changes you cannot watch yourself. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Event-Triggered Alerts

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Use event-triggered alerts for changes you cannot watch yourself. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Name the event precisely, such as a price drop below a figure or a reply from a named sender.
2. Require the alert to state old value, new value and time.
3. Set a cooldown so one event cannot alert ten times.
4. Decide the action the alert should recommend, not just report.

## Message to send

```text
Please handle this: Use event-triggered alerts for changes you cannot watch yourself. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

The free core is documented at $0 with an unpublished numerical usage limit that refills through the week, and chat continues at the limit. Track your own task volume; do not assume a quota that Pally has not published.

## Evidence of done

Alerts carrying old value, new value and a recommendation. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Vague triggers fire on trivia; precision is the whole design.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

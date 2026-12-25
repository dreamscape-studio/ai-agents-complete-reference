---
name: pally-slack-digest
description: Digest connected Slack into decisions and mentions. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Slack Digest for Busy Channels

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Digest connected Slack into decisions and mentions. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Name the channels and the period.
2. Separate mentions of you, decisions and general chatter.
3. Link each item to its thread.
4. Forbid posting to Slack as part of a digest unless approved.

## Message to send

```text
Please handle this: Digest connected Slack into decisions and mentions. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Persistent memory of people, plans and details is documented, and the privacy policy states data may train or evaluate Pally models unless you opt out, with Google data excluded from generalised training. Memory is a convenience and an exposure; audit both.

## Evidence of done

A digest where every item links to its thread. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- A digest that paraphrases without links cannot be verified or acted on.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

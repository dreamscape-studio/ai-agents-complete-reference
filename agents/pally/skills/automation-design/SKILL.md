---
name: pally-automation-design
description: Design documented custom automations that stay quiet until they matter. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Custom Automation Design

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Design documented custom automations that stay quiet until they matter. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. State the trigger, the condition and the exact message you want.
2. Add a stop condition and an expiry date to every automation.
3. Test with one harmless trigger before trusting it.
4. Review active automations monthly and delete the forgotten ones.

## Message to send

```text
Please handle this: Design documented custom automations that stay quiet until they matter. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Pally is messaging-native: it lives in iMessage, RCS with SMS fallback, WhatsApp or Telegram, plus phone calls and email, with no ordinary Pally mobile app to install. Write instructions as short, complete messages, because the thread is the interface and the audit trail.

## Evidence of done

An automation list with triggers, stop conditions and expiries. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- An automation without an expiry becomes permanent noise.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

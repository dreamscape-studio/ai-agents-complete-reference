# Folk — Templates

[All agents](../README.md) | [Repository home](../../README.md)

**Templates** | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Folk, Nozomio Labs, or Nozomio, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. This section is original writing under the repository MIT licence; no vendor text is copied.


Original templates for delegating to Folk and reviewing what it does. Full
library: [templates/](templates/README.md).

## Delegation brief (copy into the thread)

```text
Job: [one sentence]
Channel: [iMessage / Telegram / WhatsApp / app / web]
Cadence: [once / daily at time / check every interval]
Threshold: [alert me only if ...]
Approval rule: [draft only / ask before sending, booking, buying]
Quiet hours: [start-end, timezone]
Expiry / stop: [date or stop word]
Report format: [max lines, must include sources/prices/times]
```

## Watcher specification

```text
Watch: [item, link or exact name]
Signal: [price below X / back in stock / delay over N minutes]
Check cadence: [daily / hourly]
Alert once or every change: [choose]
Stop: [date]
Budget ceiling if buying is later approved: [amount, currency]
```

## Routine specification

```text
Routine: [morning brief / check-in / streak / study sprint]
Time and days: [...]
Inputs: [calendar, weather, goal, notes]
Output shape: [sections, max lines]
Tone: [gentle / direct / relentless]
Pause conditions: [travel, weekends, when I say pause]
Review date: [reassess after 7 days]
```

## Approval request Folk should send you

```text
Ready to [send/book/buy]: [exact text or item]
Cost / recipient / time: [...]
Why now: [one line]
Reply YES to proceed, EDIT to change, NO to drop.
```

## Weekly review (ask Folk to fill, then correct it)

```text
Routines that fired: [...]
Watchers that alerted: [...]
Memory added or changed: [...]
Connected apps used: [...]
Limits hit: [...]
Keep / tune / delete next week: [...]
```

## Memory correction note

```text
Wrong: [what Folk remembers]
Correct: [replacement, or ERASE]
Scope: [all characters / this character only]
Confirm by repeating the corrected version.
```

## Character sheet (18+)

```text
Name: [...]
One-line description: [...]
Voice: [how they text]
Boundaries: [topics, explicit content never, text-first hours]
Shared memory use: [what they may reference]
Story state: [where we left off]
```

## Incident note (when something goes wrong)

```text
When: [date/time, channel]
What I asked: [...]
What Folk did: [...]
What I expected: [...]
Harm or cost: [...]
Fix requested: [forget / disconnect / refund path / human support]
```

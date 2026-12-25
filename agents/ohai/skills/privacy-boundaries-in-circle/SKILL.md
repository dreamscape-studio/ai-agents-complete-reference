---
name: privacy-boundaries-in-circle
description: "Privacy Boundaries In Circle skill."
---

# Privacy boundaries in the Circle

[Ohai overview](../../README.md) | [Skills index](../README.md)

> Original community material for Ohai, the household/family assistant with a shared Circle, synced calendars, extracted school/sports updates, morning summaries, assigned to-dos, and meal/grocery help. Checked against the reference pages in this section (2026-12-25). Anything not documented there is marked NOT VERIFIED; paying bills and booking appointments are NOT VERIFIED, so this material treats them as reminders and preparation only.

## When to use this skill
Shared does not mean everything. This is a household-coordination skill: it uses Ohai's documented strengths (synced calendars, forwarded school/sports updates, shared Circle tasks and reminders, morning summaries, meal and grocery lists) and keeps final approvals, payments and sending with a human.

## Inputs to gather first
- Each member's private categories
- children's ages

## Workflow
1. Agree what never enters the Circle: work details, personal health, surprises being planned
2. use personal calendars for private events and share only busy blocks
3. review membership when relationships or carers change
4. remove access promptly when someone leaves the household

## Ask Ohai
```text
Help me with: privacy boundaries in the circle. Use only the details I give you here and what is already on our shared calendar. Show me the plan first, name an owner for every item, and flag anything with a missing date, time or person instead of guessing. Do not pay, book or send anything; those steps stay with me.
```

## Output that counts as done
Sharing that respects each person's privacy. It should be visible to the right Circle members, carry a date or deadline where one exists, and be checkable in under a minute against the source (newsletter, timetable, receipt or message).

## Common failure
A surprise party visible to the guest of honour.

## Review after first use
- Did the morning summary surface this at the right moment, or too late to act?
- Did anyone duplicate work because claiming the task was unclear?
- What detail was missing that forced a follow-up question? Add it to the inputs next time.

## Worked example

Scenario: an old export containing school names, phone numbers and health notes that someone has asked you to forward 'for context'. The job is privacy boundaries in the circle. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Each member's private categories — the actual item for this run, not the category name
- Children's ages — named concretely, with dates or versions where they exist
- Plus, stated up front: what the recipient actually needs, what must never leave the household, and where the original is kept.

Request: "Privacy boundaries in the circle. Constraints: what the recipient actually needs, what must never leave the household, and where the original is kept. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Sharing that respects each person's privacy, produced for the Wednesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — a surprise party visible to the guest of honour.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **Redaction removes names but leaves phone numbers, school names or dates that re-identify people.** Recovery: search the redacted copy for known identifiers before sending, and record that the search was done.
- **Access is granted for one task and never expires, so a helper keeps seeing family data months later.** Recovery: set an expiry or review date when access is granted, and check it on that date.
- **Deletion is requested from the agent but copies remain in exports, threads or backups.** Recovery: list every place the data lives and confirm deletion or retention in each, marking unconfirmed ones NOT VERIFIED.

## Verification checklist

- [ ] The evidence this skill promises actually exists: sharing that respects each person's privacy.
- [ ] The middle step was really done, not skipped: "review membership when relationships or carers change".
- [ ] The shared copy was searched for known identifiers after redaction.
- [ ] Every access grant has an owner, purpose and expiry.
- [ ] Deletion or retention is confirmed per location, not assumed.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Share the smallest slice that does the job; full exports are never the answer to a small question.
- Children's data gets the strictest boundary: named people, named purpose, expiry date.
- Keep the unredacted original separately, with tighter access than any copy you share.
- Ohai-specific boundary: anything placed in the shared Circle is visible to its members, so decide audience before content, especially for children's details. Shared calendars and family task coordination are Premium features, and booking appointments or paying bills are NOT VERIFIED as current capabilities — this skill treats them as reminders and preparation, with the transaction done by a human (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Ohai capability: shared household calendars, assigned to-dos, shared reminders and prep/packing lists (Premium) (see [capabilities](../../capabilities.md)). The safety rules above follow [Ohai safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ohai sources.

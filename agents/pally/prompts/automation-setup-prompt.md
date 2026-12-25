# Pally — Automation Setup Prompt

[Pally overview](../README.md) | [Prompts](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Create one quiet, bounded automation.

## Copy-ready prompt

Replace bracketed parts. Keep the approval gate; it is the point of the prompt.

```text
Automation Setup: Create one quiet, bounded automation.
- Trigger only on the event I name precisely
- Message me with old value, new value and time
- Apply the cooldown I set so it cannot spam
- Expire on the date I set unless I renew it
Constraints: [dates/times, budget ceiling, people who may be contacted].
Ask me before paying, booking, cancelling or sending anything in my name.
When done, send: an automation with trigger, cooldown and expiry.
If something is unknown, say so instead of guessing.
```

## Stricter variant

Add this line when money or other people are involved:

```text
Show me the exact total, recipient and terms first, and wait for my explicit yes quoting them. If anything changes after my yes, ask again from scratch.
```

## Follow-ups worth sending

- "What did you rely on for that answer? Link the source or quote the message."
- "What is still open, and what do you need from me?"
- "Repeat back the standing rule you applied here."

## What a good reply contains

An automation with trigger, cooldown and expiry. Anything less is a progress note, not completion.

## Pally-specific note

How the free core is funded, including whether merchants pay fees on bookings or purchases, is NOT VERIFIED in the sources checked. Before approving any agent-made booking, compare the total against booking direct and ask what fees are included.

## Watch out

A vague trigger that fires on trivia forever.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

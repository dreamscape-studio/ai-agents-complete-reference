# Pally — Group Dinner Coordination Prompt

[Pally overview](../README.md) | [Prompts](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Converge a group on one dinner plan.

## Copy-ready prompt

Replace bracketed parts. Keep the approval gate; it is the point of the prompt.

```text
Group Dinner Coordination: Converge a group on one dinner plan.
- Collect constraints from each person once
- Propose two concrete venue and time options
- Name the decider and deadline if the group stalls
- Send the final plan with cost split in one message
Constraints: [dates/times, budget ceiling, people who may be contacted].
Ask me before paying, booking, cancelling or sending anything in my name.
When done, send: a final plan message with place, time and split.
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

A final plan message with place, time and split. Anything less is a progress note, not completion.

## Pally-specific note

Persistent memory of people, plans and details is documented, and the privacy policy states data may train or evaluate Pally models unless you opt out, with Google data excluded from generalised training. Memory is a convenience and an exposure; audit both.

## Watch out

Open-ended polling that never converges.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

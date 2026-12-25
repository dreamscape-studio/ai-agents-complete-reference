# Pally — Change My Booking Prompt

[Pally overview](../README.md) | [Prompts](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Change an existing booking without losing it.

## Copy-ready prompt

Replace bracketed parts. Keep the approval gate; it is the point of the prompt.

```text
Change My Booking: Change an existing booking without losing it.
- Use my confirmation number and original terms
- Ask the change cost before authorising anything
- Keep the original until the replacement is confirmed
- Send me the new confirmation in writing
Constraints: [dates/times, budget ceiling, people who may be contacted].
Ask me before paying, booking, cancelling or sending anything in my name.
When done, send: new confirmation with change fee stated.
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

New confirmation with change fee stated. Anything less is a progress note, not completion.

## Pally-specific note

Connecting WhatsApp, iMessage, email, a read-only bank account and saved website logins is extensive exposure. Connect one account at a time, narrowest scope first, and keep a register with a revocation path for each.

## Watch out

Cancel-and-rebook at a worse price disguised as a change.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

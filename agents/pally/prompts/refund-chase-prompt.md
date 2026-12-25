# Pally — Refund Chase Prompt

[Pally overview](../README.md) | [Prompts](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Start a bounded refund chase by call and message.

## Copy-ready prompt

Replace bracketed parts. Keep the approval gate; it is the point of the prompt.

```text
Refund Chase: Start a bounded refund chase by call and message.
- Use the order proof and promised refund I provide
- Call the merchant and reference the promise and its date
- Agree no substitute offer without asking me
- Report who you spoke to, what they said and any reference number
Constraints: [dates/times, budget ceiling, people who may be contacted].
Ask me before paying, booking, cancelling or sending anything in my name.
When done, send: a call report and a dated next chase step.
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

A call report and a dated next chase step. Anything less is a progress note, not completion.

## Pally-specific note

How the free core is funded, including whether merchants pay fees on bookings or purchases, is NOT VERIFIED in the sources checked. Before approving any agent-made booking, compare the total against booking direct and ask what fees are included.

## Watch out

Accepting store credit or a new promise without your approval.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

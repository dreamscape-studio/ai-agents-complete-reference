# Pally — Delivery Status Prompt

[Pally overview](../README.md) | [Prompts](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Track a delivery by exception.

## Copy-ready prompt

Replace bracketed parts. Keep the approval gate; it is the point of the prompt.

```text
Delivery Status: Track a delivery by exception.
- Check the order and tracking I provide on my cadence
- Report only status changes, not no-news
- Escalate to the seller if the promised date passes
- Ask me refund or reship before agreeing either
Constraints: [dates/times, budget ceiling, people who may be contacted].
Ask me before paying, booking, cancelling or sending anything in my name.
When done, send: change-only delivery updates with escalation.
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

Change-only delivery updates with escalation. Anything less is a progress note, not completion.

## Pally-specific note

The free core is documented at $0 with an unpublished numerical usage limit that refills through the week, and chat continues at the limit. Track your own task volume; do not assume a quota that Pally has not published.

## Watch out

Agreeing a reship when you wanted a refund.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

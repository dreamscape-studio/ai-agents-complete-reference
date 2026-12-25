# Pally — Cancel Subscription Prompt

[Pally overview](../README.md) | [Prompts](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Cancel one subscription and prove it.

## Copy-ready prompt

Replace bracketed parts. Keep the approval gate; it is the point of the prompt.

```text
Cancel Subscription: Cancel one subscription and prove it.
- Cancel through the official route for the service I name
- Capture the cancellation confirmation
- State the final billing date and any refund due
- Watch the next billing date and alert me if charged
Constraints: [dates/times, budget ceiling, people who may be contacted].
Ask me before paying, booking, cancelling or sending anything in my name.
When done, send: cancellation confirmation and a watched billing date.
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

Cancellation confirmation and a watched billing date. Anything less is a progress note, not completion.

## Pally-specific note

Pally is messaging-native: it lives in iMessage, RCS with SMS fallback, WhatsApp or Telegram, plus phone calls and email, with no ordinary Pally mobile app to install. Write instructions as short, complete messages, because the thread is the interface and the audit trail.

## Watch out

On-screen cancellation that still bills next cycle.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.

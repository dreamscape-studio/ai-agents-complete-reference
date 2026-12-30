# SillyTavern — consistency checking across sessions (prompt)

[SillyTavern overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for SillyTavern

SillyTavern is locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model. This prompt guide is written for that shape and ties directly to your consistency checking across sessions work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current consistency checking across sessions setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. State the goal for consistency checking across sessions in one sentence, with constraints and a deadline.
2. Prepare the inputs only you know; remove secrets and other people's private data.
3. Run a small first pass with SillyTavern and read the result critically.
4. Correct course explicitly: name what to keep and what to change.
5. Save the useful output where you will actually find it again.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: frontend only: it ships no model, so you must connect a backend or API key before anything answers.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Frontend only: it ships no model, so you must connect a backend or API key before anything answers
- Steep learning curve by design; not a ready-to-chat general assistant
- No built-in multi-user account system like Open WebUI; a personal power tool
- Vendor claims are documented claims, not independent tests.

## Copy-ready prompt

```text
Help me with consistency checking across sessions.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

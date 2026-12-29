# Stop a trial converting (Boski prompt)

[Boski overview](../README.md) | [Prompts index](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Purpose

Stop a trial converting: a ready-to-copy prompt for Boski's documented money-saving and shopping errands. Replace bracketed parts, keep the approval gate, and treat any capability beyond the documented set as NOT VERIFIED until the agent demonstrates it on a low-stakes task.

## Prompt

```text
Watch my [service] trial ending [date]; remind me [days] before and cancel only if I say so. Ask me before paying, cancelling or sending anything in my name. Show totals and evidence, mark unknowns as unknown, and separate claimed, promised and realised savings.
```

## Variables

| Variable | Note |
|---|---|
| service | fill before sending |
| end date | fill before sending |
| reminder lead time | fill before sending |

## Expected output

Reminder plus recorded decision. The reply should name amounts, dates and sources so you can check it against the invoice, statement or listing yourself.

## Reject the result if

- It contains: silent cancellation or silent conversion.
- Totals omit shipping, taxes or fees where they apply.
- A promised credit or refund is reported as money already saved.
- It asks you to paste a password, one-time code or full card number into chat; never do that.

## Copy-ready prompt

```text
Help me with stop trial conversion.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

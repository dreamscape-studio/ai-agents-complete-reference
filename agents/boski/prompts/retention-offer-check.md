# Retention offer check (Boski prompt)

[Boski overview](../README.md) | [Prompts index](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Purpose

Retention offer check: a ready-to-copy prompt for Boski's documented money-saving and shopping errands. Replace bracketed parts, keep the approval gate, and treat any capability beyond the documented set as NOT VERIFIED until the agent demonstrates it on a low-stakes task.

## Prompt

```text
Evaluate this retention offer [terms] versus cancelling, over the full term it imposes. Ask me before paying, cancelling or sending anything in my name. Show totals and evidence, mark unknowns as unknown, and separate claimed, promised and realised savings.
```

## Variables

| Variable | Note |
|---|---|
| offer terms | fill before sending |
| current price | fill before sending |

## Expected output

Total-cost comparison both ways. The reply should name amounts, dates and sources so you can check it against the invoice, statement or listing yourself.

## Reject the result if

- It contains: headline discount without lock-in cost.
- Totals omit shipping, taxes or fees where they apply.
- A promised credit or refund is reported as money already saved.
- It asks you to paste a password, one-time code or full card number into chat; never do that.

## Copy-ready prompt

```text
Help me with retention offer check.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

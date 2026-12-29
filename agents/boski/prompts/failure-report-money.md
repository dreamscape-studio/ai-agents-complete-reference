# Failure report for a money errand (Boski prompt)

[Boski overview](../README.md) | [Prompts index](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Purpose

Failure report for a money errand: a ready-to-copy prompt for Boski's documented money-saving and shopping errands. Replace bracketed parts, keep the approval gate, and treat any capability beyond the documented set as NOT VERIFIED until the agent demonstrates it on a low-stakes task.

## Prompt

```text
That errand failed: report what you tried, where it stopped, any money moved, and the safest next option. Ask me before paying, cancelling or sending anything in my name. Show totals and evidence, mark unknowns as unknown, and separate claimed, promised and realised savings.
```

## Variables

| Variable | Note |
|---|---|
| failed errand | fill before sending |

## Expected output

Failure report with money state. The reply should name amounts, dates and sources so you can check it against the invoice, statement or listing yourself.

## Reject the result if

- It contains: retry of a payment without approval.
- Totals omit shipping, taxes or fees where they apply.
- A promised credit or refund is reported as money already saved.
- It asks you to paste a password, one-time code or full card number into chat; never do that.

## Copy-ready prompt

```text
Help me with failure report money.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

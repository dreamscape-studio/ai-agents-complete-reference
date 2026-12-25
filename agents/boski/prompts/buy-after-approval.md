# Buy after approval (Boski prompt)

[Boski overview](../README.md) | [Prompts index](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## Purpose

Buy after approval: a ready-to-copy prompt for Boski's documented money-saving and shopping errands. Replace bracketed parts, keep the approval gate, and treat any capability beyond the documented set as NOT VERIFIED until the agent demonstrates it on a low-stakes task.

## Prompt

```text
Prepare checkout for [item, variant, quantity] and show delivered total, delivery date and returns terms; wait for my yes. Ask me before paying, cancelling or sending anything in my name. Show totals and evidence, mark unknowns as unknown, and separate claimed, promised and realised savings.
```

## Variables

| Variable | Note |
|---|---|
| item | fill before sending |
| variant | fill before sending |
| quantity | fill before sending |
| ceiling | fill before sending |

## Expected output

Approval packet. The reply should name amounts, dates and sources so you can check it against the invoice, statement or listing yourself.

## Reject the result if

- It contains: purchase before explicit approval.
- Totals omit shipping, taxes or fees where they apply.
- A promised credit or refund is reported as money already saved.
- It asks you to paste a password, one-time code or full card number into chat; never do that.

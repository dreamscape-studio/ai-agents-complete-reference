# Voice brief read-back

[Grok Bot overview](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## When to use it

After dictating instructions.

## Copy-ready prompt

```text
I just dictated a brief. Read it back as structured fields: goal, constraints, amounts, dates, approval gate, evidence. Highlight any name or number you are unsure you heard correctly. Start only after I confirm.
```

## Why it is shaped this way

The prompt names the Bot's boundary, keeps risky steps behind allow once, and asks for evidence instead of a bare claim of success. Replace bracketed parts; do not paste passwords, one-time codes, or full card numbers into any Bot chat.

## Evidence to expect

Structured read-back for confirmation. If the Bot cannot produce it, treat the task as unfinished and ask what blocked it.


- [Category index](README.md)
- [Grok Bot overview](../README.md)

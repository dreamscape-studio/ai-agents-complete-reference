# Invoice chase drafts

[Grok Bot overview](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## When to use it

Overdue invoices.

## Copy-ready prompt

```text
For invoices [list], draft polite chase messages at [tone]. Show me each draft with amount, due date, and days overdue. Send nothing until I approve each one. Stop chasing anyone who has paid or disputed.
```

## Why it is shaped this way

The prompt names the Bot's boundary, keeps risky steps behind allow once, and asks for evidence instead of a bare claim of success. Replace bracketed parts; do not paste passwords, one-time codes, or full card numbers into any Bot chat.

## Evidence to expect

Drafts with invoice facts. If the Bot cannot produce it, treat the task as unfinished and ask what blocked it.


- [Category index](README.md)
- [Grok Bot overview](../README.md)

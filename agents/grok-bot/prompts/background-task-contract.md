# Background task contract

[Grok Bot overview](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## When to use it

Leaving a Bot working unattended.

## Copy-ready prompt

```text
Work on [task] while I am away. You may proceed alone on [parts]; stop and wait on [parts]. Report by [time] with [evidence]. If a sign-in, CAPTCHA, or approval blocks you, stop that branch, note it, and continue the rest. Do not retry payments or sends.
```

## Why it is shaped this way

The prompt names the Bot's boundary, keeps risky steps behind allow once, and asks for evidence instead of a bare claim of success. Replace bracketed parts; do not paste passwords, one-time codes, or full card numbers into any Bot chat.

## Evidence to expect

Timestamped report with blockers. If the Bot cannot produce it, treat the task as unfinished and ask what blocked it.


- [Category index](README.md)
- [Grok Bot overview](../README.md)

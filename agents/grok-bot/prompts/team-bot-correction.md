# Team Bot correction

[Grok Bot overview](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## When to use it

After a Team Bot error in Slack or Teams.

## Copy-ready prompt

```text
You posted [error] in [channel]. Draft a correction that states the right fact and its source, without blaming anyone. Show me the draft before posting. Then tell me what instruction change prevents a repeat.
```

## Why it is shaped this way

The prompt names the Bot's boundary, keeps risky steps behind allow once, and asks for evidence instead of a bare claim of success. Replace bracketed parts; do not paste passwords, one-time codes, or full card numbers into any Bot chat.

## Evidence to expect

Correction draft plus prevention change. If the Bot cannot produce it, treat the task as unfinished and ask what blocked it.


- [Category index](README.md)
- [Grok Bot overview](../README.md)

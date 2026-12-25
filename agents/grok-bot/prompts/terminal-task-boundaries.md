# Terminal task with boundaries

[Grok Bot overview](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## When to use it

Shell work on the shared computer.

## Copy-ready prompt

```text
Using the terminal, do [task] inside [folder] only. Show me any command that deletes, overwrites, or moves files before running it. List files changed when done. Touch nothing outside [folder].
```

## Why it is shaped this way

The prompt names the Bot's boundary, keeps risky steps behind allow once, and asks for evidence instead of a bare claim of success. Replace bracketed parts; do not paste passwords, one-time codes, or full card numbers into any Bot chat.

## Evidence to expect

Command list and changed-files report. If the Bot cannot produce it, treat the task as unfinished and ask what blocked it.


- [Category index](README.md)
- [Grok Bot overview](../README.md)

# Coding subagent brief

[Grok Bot overview](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## When to use it

Delegating a code change.

## Copy-ready prompt

```text
Delegate this change: [behaviour]. Constraints: do not touch [areas]; tests [names] must pass. Return a diff summary and the actual test output. Do not merge or deploy; I approve that separately.
```

## Why it is shaped this way

The prompt names the Bot's boundary, keeps risky steps behind allow once, and asks for evidence instead of a bare claim of success. Replace bracketed parts; do not paste passwords, one-time codes, or full card numbers into any Bot chat.

## Evidence to expect

Diff summary plus test output. If the Bot cannot produce it, treat the task as unfinished and ask what blocked it.


- [Category index](README.md)
- [Grok Bot overview](../README.md)

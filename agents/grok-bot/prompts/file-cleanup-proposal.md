# File cleanup proposal

[Grok Bot overview](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## When to use it

Tidying the shared filesystem.

## Copy-ready prompt

```text
Inventory [folder] and propose a cleanup: duplicates, stale files, and a naming scheme. Move and delete nothing yet. Warn me which routines or Bots reference paths you propose changing.
```

## Why it is shaped this way

The prompt names the Bot's boundary, keeps risky steps behind allow once, and asks for evidence instead of a bare claim of success. Replace bracketed parts; do not paste passwords, one-time codes, or full card numbers into any Bot chat.

## Evidence to expect

Proposal with path-impact warnings. If the Bot cannot produce it, treat the task as unfinished and ask what blocked it.


- [Category index](README.md)
- [Grok Bot overview](../README.md)

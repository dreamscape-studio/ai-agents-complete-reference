# Price watch alert setup

[Grok Bot overview](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## When to use it

Watching a purchase.

## Copy-ready prompt

```text
Watch [exact product/variant] at [sellers]. Alert me only if the total delivered price falls below [amount]. Include delivery and taxes in every alert and state when you checked. Never buy without my fresh approval. Check at most [frequency] to protect the usage pool.
```

## Why it is shaped this way

The prompt names the Bot's boundary, keeps risky steps behind allow once, and asks for evidence instead of a bare claim of success. Replace bracketed parts; do not paste passwords, one-time codes, or full card numbers into any Bot chat.

## Evidence to expect

Alert rule confirmed with frequency. If the Bot cannot produce it, treat the task as unfinished and ask what blocked it.


- [Category index](README.md)
- [Grok Bot overview](../README.md)

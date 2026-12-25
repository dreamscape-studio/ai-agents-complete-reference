# Browser task with approval gate

[Grok Bot overview](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## When to use it

Web tasks on the cloud computer.

## Copy-ready prompt

```text
On [site], prepare [outcome] up to the final step. Show me the exact total, terms, and what you are about to confirm, then wait for my allow once. If a passkey, CAPTCHA, QR, or bank step appears, stop and tell me what you need from me.
```

## Why it is shaped this way

The prompt names the Bot's boundary, keeps risky steps behind allow once, and asks for evidence instead of a bare claim of success. Replace bracketed parts; do not paste passwords, one-time codes, or full card numbers into any Bot chat.

## Evidence to expect

Final-step summary awaiting approval. If the Bot cannot produce it, treat the task as unfinished and ask what blocked it.


- [Category index](README.md)
- [Grok Bot overview](../README.md)

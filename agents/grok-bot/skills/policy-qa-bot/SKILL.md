---
name: policy-qa-bot
description: Answer policy questions with the clause, not a paraphrase.
---

# Policy Q&A Bot

[Grok Bot overview](../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Grok Bot or its maker. Official sources win on conflict. Unconfirmed items are marked NOT VERIFIED.

## Purpose

Answer policy questions with the clause, not a paraphrase. This skill is written for Grok Bot specifically: named Bots working from one persistent shared cloud computer, with approval prompts (allow once, allow always, deny) and a shared weekly usage pool.

## Inputs to gather first

Policy library; effective dates; owner per policy

## Procedure

1. Require the document name and section per answer
2. Flag where two policies conflict
3. Refuse to interpret beyond the text and escalate instead
4. Re-check after every policy update

## Approval and shared-computer notes

- Keep sending, spending, booking, deleting, and account changes behind allow once until a long clean record earns a narrow exception.
- Remember every personal Bot shares the same computer, files, and sign-ins; scope in words is not isolation in fact.
- Schedule heavy work with the shared weekly usage pool in mind, and keep headroom for urgent tasks.

## Evidence of done

Answers citing section and effective date. Check it against the source app, file, or confirmation rather than trusting the Bot's summary alone.

## Failure mode to watch

Paraphrased policy becomes unofficial policy.

## Related pages

- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [All skills](../README.md)

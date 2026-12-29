---
name: newsletter-send-automation
description: "Use when automating newsletter assembly, segmentation, and sending."
license: MIT
---

# Newsletter Send Automation

## When to use

Recurring newsletters take hours of manual work.

## Inputs

- Subscriber list and segments
- Content sources
- Sending platform
- Compliance requirements

## Steps

1. Segment subscribers by interest or behaviour with consent records
2. Build a reusable template with content blocks
3. Automate welcome and re-engagement sequences separately
4. Test sends to seed addresses across mail clients
5. Monitor bounces, unsubscribes, and spam complaints after each send

## Output

Newsletter automation with segments and test sends.

## Quality checks

- Consent and unsubscribe handled correctly
- Test sends reviewed before launch
- Bounce and complaint rates monitored

## Limits

- Anti-spam law applies
- Never buy or scrape subscriber lists
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.

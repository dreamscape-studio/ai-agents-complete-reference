---
name: news-digest-automation
description: "Use when producing a scheduled digest of news on chosen topics from trusted sources."
license: MIT
---

# News Digest Automation

## When to use

Staying informed takes scattered browsing time.

## Inputs

- Topics and regions
- Trusted sources
- Delivery time and channel
- Length preference

## Steps

1. Select sources with editorial standards per topic
2. Collect headlines and summaries on schedule
3. Deduplicate the same story across outlets
4. Order by significance, not only recency
5. Link every item to its original article

## Output

A sourced news digest at a fixed time.

## Quality checks

- Every item links to its source
- Duplicate stories merged
- Sources are named and trusted

## Limits

- Digests summarise
- Verify important claims in originals
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.

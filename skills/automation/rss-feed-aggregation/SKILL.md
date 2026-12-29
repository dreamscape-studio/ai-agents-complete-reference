---
name: rss-feed-aggregation
description: "Use when collecting articles from many sources into one filtered reading stream."
license: MIT
---

# RSS Feed Aggregation

## When to use

Keeping up with sources means visiting many sites.

## Inputs

- Source list
- Topics and keywords
- Reading app
- Update frequency

## Steps

1. Collect feeds from blogs, journals, and news sources
2. Filter by keywords and exclude noise terms
3. Deduplicate syndicated copies of the same story
4. Deliver a daily digest grouped by topic
5. Prune sources that stop publishing or drop in quality

## Output

A filtered digest from curated feeds.

## Quality checks

- Duplicates removed
- Digest grouped by topic
- Source list pruned quarterly

## Limits

- Respect feed terms
- Aggregation for personal reading differs from republishing
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.

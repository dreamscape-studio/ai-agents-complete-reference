---
name: broken-link-checker
description: "Use when scanning sites and documents for dead links on a schedule."
license: MIT
---

# Broken Link Checker

## When to use

Link rot embarrasses and loses visitors.

## Inputs

- Sites or document sets
- Check frequency
- Owners per section
- Redirect policy

## Steps

1. Crawl internal and external links with polite rate limits
2. Classify failures: gone, moved, timeout, blocked
3. Fix internal links at source and add redirects for moved pages
4. Report external failures to section owners
5. Re-check after fixes and track trend

## Output

Link health reports with fixes verified.

## Quality checks

- Failures classified by cause
- Fixes re-checked automatically
- Trend improves over time

## Limits

- Some sites block checkers
- Verify failures manually before removing links
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.

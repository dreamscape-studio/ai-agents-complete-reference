---
name: sitemap-generation
description: "Use when generating and maintaining XML sitemaps that reflect real site structure."
license: MIT
---

# Sitemap Generation

## When to use

Search engines miss pages or crawl dead ones.

## Inputs

- Site platform
- Page types to include
- Update frequency
- Search console access

## Steps

1. Generate sitemaps from the CMS or route list automatically
2. Exclude drafts, admin, and duplicate parameter pages
3. Include last-modified dates honestly
4. Submit and monitor in search console
5. Alert on sitemap errors or sudden URL count changes

## Output

Automated sitemaps monitored in search console.

## Quality checks

- Only canonical public pages listed
- Errors alert promptly
- URL count changes explained

## Limits

- Sitemaps aid discovery
- They do not force indexing
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.

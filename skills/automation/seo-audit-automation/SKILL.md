---
name: seo-audit-automation
description: "Use when running scheduled technical SEO checks: titles, meta, speed, and indexation."
license: MIT
---

# SEO Audit Automation

## When to use

Search visibility drops without anyone noticing causes.

## Inputs

- Site structure
- Target pages
- Analytics access
- Reporting cadence

## Steps

1. Crawl for missing titles, duplicate meta, and broken canonicals
2. Check indexation of important pages
3. Measure page speed on key templates
4. Monitor ranking and traffic changes with annotations
5. Report issues by impact with owner assignments

## Output

Scheduled SEO audit reports ranked by impact.

## Quality checks

- Critical pages verified indexable
- Issues ranked, not dumped raw
- Changes annotated against releases

## Limits

- Search algorithms change
- Audits support, not guarantee, rankings
- Test on copies or a small pilot first; keep a log and an undo path for anything that moves, sends, or deletes.
- Get explicit human approval before automation sends messages, spends money, or deletes data.
- Store credentials in a secrets manager or vault, never in scripts, documents, or chat.

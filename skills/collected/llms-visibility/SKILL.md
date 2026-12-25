---
name: llms-visibility
description: "Make a website readable and discoverable by LLMs and AI agents using standard HTTP and Markdown routes."
license: MIT
---

# Llms Visibility

- Source: evilmartians/agent-skills (skills/llms-visibility)
- Author: Evil Martians
- Licence: MIT
- Source URL: https://github.com/evilmartians/agent-skills/blob/HEAD/skills/llms-visibility/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

A site owner wants AI assistants and coding agents to read their docs/blog/landing pages correctly. Not traditional SEO, sitemaps, or accessibility audits.

## Inputs

Site URL, hosting/framework, robots.txt, and which AI clients the owner wants to allow or block.

## Steps

1. Audit robots.txt first, including its HTTP status: a 5xx or 429 can read as a whole-site block. Confirm the site is not blocking the AI clients it wants; know which bot each rule affects (providers run several, and some tokens are not crawlers).
2. Serve clean server-rendered HTML for chat assistants, which read the same HTML a browser gets.
3. Add Markdown routes (.md URLs and Accept: text/markdown content negotiation) for coding agents, with a short Markdown 404 that links back to the index.
4. Add Link rel=alternate / describedby headers pointing to the most specific index.
5. Treat llms.txt / llms-full.txt as cheap extras with few committed readers: curate llms.txt like a README, keep it to a few thousand tokens, link section indexes, use absolute URLs, and keep descriptions plain and instruction-free.
6. Reject debunked patterns: ai.txt, AI meta tags, hidden 'for AI' comments, AI toggle buttons, user-agent sniffing, JSON-LD added for LLMs.
7. Verify each route with real requests and record status codes and content types.

## Outputs

A site readable as HTML by assistants and as Markdown by agents, with verified robots/index behaviour.

## Limits and pitfalls

Visibility is not citation: no provider guarantees inclusion. Do not claim GEO/AEO results that were not measured.

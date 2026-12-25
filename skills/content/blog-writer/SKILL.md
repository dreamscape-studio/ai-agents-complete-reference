---
name: blog-writer
description: "Use when writing or revising a developer-facing article around one defensible angle with current evidence."
license: MIT
---

# Blog Writer

- Source: kriscard/Skills
- Author: Kris Card
- Licence: MIT
- Source URL: https://github.com/kriscard/Skills/blob/HEAD/skills/writing/blog/SKILL.md
- Copyright: Copyright (c) 2025 Kris Card

> Adapted from the source above under the MIT licence. Attribution and copyright notice are preserved in this header. Bundled scripts, references, templates, and assets from the source repository are not included; follow the workflow text and recreate any helper files you need.

## When to use

Use when writing or revising a developer-facing article around one defensible angle with current evidence.

## Workflow

# Blog writer

A post earns its length through one **angle**:

> Readers think or do X, but they should think or do Y because Z.

The user-invoked `teach` skill owns persistent learning workspaces and HTML lessons. Continue here when the artifact needs an argument, public-facing lesson, opinion, or project narrative.

## 1. Establish evidence and angle

Treat user-provided receipts, project evidence, and source backlinks as private inputs. Identify the reader, current belief or behavior, replacement, and proof.

Complete when the angle sentence is specific, supported by available evidence, and narrow enough for one primary takeaway. Ask for missing evidence before outlining.

## 2. Verify current claims

Use primary sources for changing libraries, APIs, benchmarks, or ecosystem claims. Gather only evidence that can support or challenge the angle. Personal or reflective claims can rely on clearly framed experience.

Complete when each consequential technical claim is sourced, reproduced, or labeled as experience/opinion, and credible counterevidence is represented.

## 3. Choose the shape

Choose the smallest shape that supports the angle: argument, project story, comparison, short TIL, or tutorial article with a public lesson. Load `references/story-circle.md` only when tension, failed attempts, or transformation carry the post.

Complete when every planned section advances the angle.

## 4. Outline and get approval

```markdown
Title: [specific working title]
Angle: Readers think/do X, but they should think/do Y because Z.
Hook: [concrete reason to care]
Tension: [mistake, constraint, or failed approach]
Evidence: [example, code, data, or experience]
Resolution: [replacement mental model or practice]
Takeaway: [one sentence worth remembering]
```

Write the full draft after the user approves the outline or explicitly asks to skip approval.

## 5. Draft

Follow the approved structure. Start with evidence or tension. Use concrete examples, runnable focused code, and explicit trade-offs. Explain fundamentals only when the target reader needs them.

Complete when the draft has a suggested title, a supported argument, and an ending that lands the angle rather than summarizing every section.

## 6. Review

Check:

- every section supports the angle
- claims match their evidence and confidence
- private receipts, names, URLs, metrics, and backlinks remain private
- code is verified when an environment exists, otherwise marked unverified
- filler and generic transitions are removed

Invoke `deslopify` when the draft needs a dedicated anti-slop pass.

## Publishing metadata

Add a slug, description, keyword/search intent, and link suggestions only when the user requests SEO or plans public search acquisition. Check current platform and search guidance rather than enforcing fixed character, keyword-density, link-count, or word-count formulas.

## Completion gate

The result is complete when the approved angle survives the final draft, material claims are verified or qualified, public-safety checks pass, and any unverified code or publication assumption is explicit.

## References

| Priority | Load when | Reference |
| --- | --- | --- |
| 1 | Tension, failed attempts, discovery, or transformation carries the article | `references/story-circle.md` |

## Limits

- This is an adapted text-only version; verify any tool, script, file path, price, law, or current fact against the original source and primary sources before acting.
- Do not invent missing inputs, references, metrics, or outcomes; state what is unknown.
- For legal, financial, medical, tax, or other regulated decisions, use this only as preparation and get qualified professional advice.

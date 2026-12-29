---
license: Apache-2.0
name: design-theme-system
description: "A coherent theme system: colours, type, and spacing as named tokens, light and dark modes, and both text directions from one source."
---

# Design Theme System

Original wording of an idea adopted from anthropics/skills (theme-factory) (Apache-2.0): https://github.com/anthropics/skills
No third-party text copied; attribution kept per licence.

## When to use
A coherent theme system: colours, type, and spacing as named tokens, light and dark modes, and both text directions from one source.

## Steps
1. Tokens named by meaning: surface, text, accent, danger.
2. Derive both modes from the same tokens; verify contrast.
3. Test Arabic RTL and English LTR without breakage.
4. Document each token's allowed and forbidden uses.
5. Block raw colours outside the system automatically.

## Output
A documented token system, two modes, two directions, contrast checks.

## Limits
- Weak contrast fails however elegant the theme.
- Source and licence: anthropics/skills (theme-factory) — Apache-2.0 — https://github.com/anthropics/skills (idea adopted, wording original).

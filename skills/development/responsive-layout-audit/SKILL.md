---
name: responsive-layout-audit
description: "Use when: Layout breaks at widths between phone and desktop presets."
license: MIT
---

# Responsive Layout Audit

## When to use

Layout breaks at widths between phone and desktop presets.

## Inputs

Key screens; analytics viewport distribution; design breakpoints.

## Steps

1. Test continuous widths, not only device presets
2. Find overflow, overlap, and unreadable line lengths
3. Fix with fluid units and container queries where apt
4. Verify touch targets and spacing at small widths
5. Screenshot matrix at breakpoints for regression

## Output

Responsive fixes with screenshot matrix.

## Quality checks

- No horizontal scroll
- line length sane
- targets reachable

## Limits

Designing for two widths guarantees breakage between them.

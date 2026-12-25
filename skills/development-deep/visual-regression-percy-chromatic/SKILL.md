---
name: visual-regression-percy-chromatic
description: "Use when: UI changes slip through without visual review."
license: MIT
---

# Visual Regression Percy Chromatic

Category: testing

## When to use

UI changes slip through without visual review. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Component library
- Pages
- Review workflow

## Steps

1. Capture components in Storybook via Chromatic or Percy.
2. Stabilise dynamic content: freeze dates, seed data.
3. Review diffs in PR with approve/reject workflow.
4. Cover responsive breakpoints and dark mode variants.
5. Mask volatile regions like ads and timestamps.
6. Track flaky snapshots and fix root causes.

## Outputs

- Visual diffs gated in pull requests.

## Limits and pitfalls

- Pixel diffs cannot judge design quality; human review remains.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

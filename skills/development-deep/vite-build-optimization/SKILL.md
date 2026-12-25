---
name: vite-build-optimization
description: "Use when: Vite build output is bloated or slow to produce."
license: MIT
---

# Vite Build Optimization

Category: frontend

## When to use

Vite build output is bloated or slow to produce. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Bundle analysis
- Plugin list
- Target browsers

## Steps

1. Analyse with rollup-plugin-visualizer before changing config.
2. Split vendor chunks manually only where caching benefits.
3. Lazy load routes with dynamic import boundaries.
4. Check sourcemaps disabled or hidden in production.
5. Use esbuild minify and modern targets to cut transpilation.
6. Audit plugins duplicating transforms on every file.

## Outputs

- Measured bundle reduction with analysis report.

## Limits and pitfalls

- Manual chunks misconfigured cause circular chunk warnings.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

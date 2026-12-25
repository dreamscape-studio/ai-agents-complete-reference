---
name: webpack-to-vite-migration
description: "Use when: Migrating legacy webpack app to Vite."
license: MIT
---

# Webpack To Vite Migration

Category: frontend

## When to use

Migrating legacy webpack app to Vite. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Webpack config
- Loaders
- Env variables
- Aliases

## Steps

1. Inventory loaders and map to Vite plugins or native support.
2. Move env vars to import.meta.env with VITE_ prefix.
3. Recreate aliases in resolve.alias and tsconfig paths.
4. Replace require.context with import.meta.glob.
5. Handle CommonJS dependencies via optimizeDeps include.
6. Compare dev startup and build output sizes before/after.

## Outputs

- Vite build with parity checklist passed.

## Limits and pitfalls

- Node polyfills webpack injected are absent in Vite by default.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

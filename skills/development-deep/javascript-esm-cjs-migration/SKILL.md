---
name: javascript-esm-cjs-migration
description: "Use when: Migrating a Node package from CommonJS to ESM breaks consumers."
license: MIT
---

# JavaScript Esm Cjs Migration

Category: languages

## When to use

Migrating a Node package from CommonJS to ESM breaks consumers. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Package.json exports
- Node versions supported
- Bundler usage

## Steps

1. Set type module and rewrite require to import with explicit extensions.
2. Add exports map with import and require conditions for dual publishing.
3. Replace __dirname with fileURLToPath(import.meta.url).
4. Audit dependencies for ESM-only releases before upgrading majors.
5. Test both entry points with node --input-type module and require().
6. Publish a major version bump; ESM migration is breaking.

## Outputs

- Dual-format package verified from both loaders.

## Limits and pitfalls

- Dual packages can load two copies of stateful modules.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

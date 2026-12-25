---
name: ember-octane-modernization
description: "Use when: Legacy Ember app modernisation to Octane idioms."
license: MIT
---

# Ember Octane Modernization

Category: frontend

## When to use

Legacy Ember app modernisation to Octane idioms. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Ember version
- Components
- Data layer

## Steps

1. Convert to Glimmer components with tracked properties.
2. Replace observers/computed with getters and tracked state.
3. Adopt Ember Data request manager or fetch-based data.
4. Template strict mode and component colocation.
5. Run ember-cli-update codemods per version step.
6. Test with qunit-dom assertions.

## Outputs

- Octane-idiomatic Ember codebase.

## Limits and pitfalls

- Big-bang rewrites stall; migrate route by route.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

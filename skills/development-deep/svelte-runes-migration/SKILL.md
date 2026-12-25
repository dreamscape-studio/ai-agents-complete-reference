---
name: svelte-runes-migration
description: "Use when: Svelte 5 runes migration from reactive declarations."
license: MIT
---

# Svelte Runes Migration

Category: frontend

## When to use

Svelte 5 runes migration from reactive declarations. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Component inventory
- Stores usage
- Svelte version

## Steps

1. Replace export let with $props and $state for local state.
2. Convert $: derivations to $derived, side effects to $effect sparingly.
3. Move shared state to .svelte.ts modules with $state.
4. Type props with interfaces and default values.
5. Test components with Testing Library Svelte.
6. Remove legacy stores where runes suffice.

## Outputs

- Runes-based components with explicit reactivity.

## Limits and pitfalls

- $effect overuse recreates the watcher spaghetti runes avoid.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

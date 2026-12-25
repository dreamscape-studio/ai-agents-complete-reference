---
name: react-server-components-boundaries
description: "Use when: React app mixes server and client components incorrectly."
license: MIT
---

# React Server Components Boundaries

Category: frontend

## When to use

React app mixes server and client components incorrectly. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Next.js or rsc framework
- Data fetching
- Interactivity map

## Steps

1. Mark client components only where state, effects or browser APIs live.
2. Fetch data in server components; pass serialisable props down.
3. Keep secrets and DB clients out of client-imported modules.
4. Use server actions for mutations with validation and revalidation.
5. Stream slow sections with Suspense boundaries and loading UI.
6. Measure bundle: client boundary placement decides JS shipped.

## Outputs

- Minimal client JS with server data fetching.

## Limits and pitfalls

- Importing a server module into client code leaks or breaks build.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

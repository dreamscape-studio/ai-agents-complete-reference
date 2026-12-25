---
name: remix-data-loading-actions
description: "Use when: Remix routes tangle fetching and mutation logic."
license: MIT
---

# Remix Data Loading Actions

Category: frontend

## When to use

Remix routes tangle fetching and mutation logic. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Route structure
- Forms
- Session handling

## Steps

1. Load data in route loaders parallel by nesting routes.
2. Mutate via actions with formData validation and redirect after POST.
3. Use useFetcher for non-navigation mutations like like buttons.
4. Return typed json responses and handle thrown Responses in ErrorBoundary.
5. Optimistic UI with fetcher.formData while pending.
6. Test loaders/actions as plain functions with Request objects.

## Outputs

- Route-centric data flow with progressive enhancement.

## Limits and pitfalls

- Client-side fetching duplicates what loaders already provide.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

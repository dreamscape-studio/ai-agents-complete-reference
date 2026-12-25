---
name: go-chi-router-api
description: "Use when: Go API with chi router middleware composition."
license: MIT
---

# Go Chi Router API

Category: backend

## When to use

Go API with chi router middleware composition. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Routes
- Middleware needs
- Auth

## Steps

1. Mount subrouters per resource with route groups.
2. Middleware order: recover, request ID, logger, auth.
3. URL params via chi.URLParam with validation.
4. Render JSON consistently with helper and error types.
5. Graceful shutdown with server timeouts configured.
6. Table-driven handler tests with httptest.

## Outputs

- Chi API with composed middleware.

## Limits and pitfalls

- Chi stays close to net/http; avoid framework lock-in habits.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

---
name: fastapi-dependency-injection
description: "Use when: FastAPI endpoints duplicate auth and DB session logic."
license: MIT
---

# FastAPI Dependency Injection

Category: backend

## When to use

FastAPI endpoints duplicate auth and DB session logic. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Endpoints
- Auth scheme
- Session management

## Steps

1. Model dependencies as functions with yield for session cleanup.
2. Compose sub-dependencies: token to user to permissions.
3. Override dependencies in tests via app.dependency_overrides.
4. Cache expensive dependencies per request with use_cache.
5. Type dependencies with Annotated for readable signatures.
6. Keep business logic out of dependencies; they wire, not decide.

## Outputs

- Composable FastAPI dependencies testable by override.

## Limits and pitfalls

- Dependency overrides leak between tests if not cleared.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

---
name: python-sqlalchemy-session-lifecycle
description: "Use when: SQLAlchemy sessions leak connections or raise DetachedInstanceError."
license: MIT
---

# Python Sqlalchemy Session Lifecycle

Category: languages

## When to use

SQLAlchemy sessions leak connections or raise DetachedInstanceError. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Engine config
- Request lifecycle
- Async or sync usage

## Steps

1. Create one sessionmaker bound to the engine; never share Session across threads.
2. Use session-per-request with context manager closing on exit.
3. Set expire_on_commit=False only when detached attribute access is intentional.
4. Use selectinload to prevent N+1 instead of lazy loading in templates.
5. For async use AsyncSession and await greenlet-safe lazy loads explicitly.
6. Assert pool checkout returns to zero in integration tests.

## Outputs

- Session lifecycle pattern with no pool exhaustion under load.

## Limits and pitfalls

- Long-lived sessions hold stale identity-map state; expire or close them.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

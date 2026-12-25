---
name: python-async-web-framework-choice
description: "Use when: Choosing Python async web framework for new service."
license: MIT
---

# Python Async Web Framework Choice

Category: languages

## When to use

Choosing Python async web framework for new service. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Throughput needs
- Team skills
- Ecosystem

## Steps

1. Benchmark FastAPI, Litestar, Django async on realistic endpoints.
2. Check middleware, auth, admin needs beyond hello world.
3. ORM async support maturity SQLAlchemy vs Django ORM.
4. Deployment uvicorn workers sizing per CPU.
5. OpenAPI generation quality for API consumers.
6. Team familiarity weighted heavily in decision matrix.

## Outputs

- Framework choice documented with benchmark evidence.

## Limits and pitfalls

- Microbenchmarks mislead; database usually bottleneck.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

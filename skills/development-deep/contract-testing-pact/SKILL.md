---
name: contract-testing-pact
description: "Use when: Microservices break each other on API changes."
license: MIT
---

# Contract Testing Pact

Category: testing

## When to use

Microservices break each other on API changes. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Consumers
- Providers
- Pact broker

## Steps

1. Write consumer tests generating pact contracts.
2. Provider verification in CI against broker contracts.
3. Use can-i-deploy checks before releasing either side.
4. Version contracts by consumer application version.
5. Mock provider states with provider state handlers.
6. Keep contracts minimal: fields actually consumed.

## Outputs

- Contract-gated service releases.

## Limits and pitfalls

- Contracts test shape, not business correctness of data.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

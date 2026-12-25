---
name: micronaut-compile-time-di
description: "Use when: Micronaut service design with compile-time DI."
license: MIT
---

# Micronaut Compile Time Di

Category: backend

## When to use

Micronaut service design with compile-time DI. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Beans
- Http clients
- Cloud target

## Steps

1. Define beans with @Singleton and constructor injection.
2. Declarative HTTP clients with @Client interfaces.
3. Configuration via @ConfigurationProperties typed binding.
4. AOP interceptors compile-time; avoid runtime proxies.
5. Native image friendly by design; verify reflection needs.
6. Test with MicronautTest and mock beans.

## Outputs

- Fast-start Micronaut service.

## Limits and pitfalls

- Compile-time processing errors surface differently than Spring.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

---
name: aspnet-core-minimal-apis
description: "Use when: ASP.NET Core minimal APIs organisation at scale."
license: MIT
---

# ASP.NET Core Minimal Apis

Category: backend

## When to use

ASP.NET Core minimal APIs organisation at scale. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Endpoints
- Auth
- Validation
- Openapi needs

## Steps

1. Group endpoints with MapGroup and shared filters.
2. TypedResults for OpenAPI-accurate responses.
3. Validation via endpoint filters or FluentValidation.
4. ProblemDetails for consistent error responses.
5. Version API with Asp.Versioning route segments.
6. Integration test with WebApplicationFactory.

## Outputs

- Organised minimal API with OpenAPI docs.

## Limits and pitfalls

- Minimal APIs without structure become Program.cs sprawl.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

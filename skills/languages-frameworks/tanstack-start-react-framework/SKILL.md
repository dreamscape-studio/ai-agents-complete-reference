---
name: tanstack-start-react-framework
description: "Use when: building an application with TanStack Start React Framework, using server functions, router loaders, and streaming SSR."
license: MIT
---

# TanStack Start React Framework

Category: languages-frameworks

## When to use

Building an application with TanStack Start React Framework, using server functions, router loaders, and streaming SSR.

## Inputs

App requirements, data sources, hosting target, auth needs, and team familiarity.

## Steps

1. Scaffold with the official starter for TanStack Start React Framework and delete demo code before adding features.
2. Design routes and data loading around server functions, router loaders, and streaming SSR so server and client responsibilities stay clear.
3. Add environment-variable handling with a committed example file and no real secrets.
4. Implement one vertical slice end to end, including error and loading states, before broadening scope.
5. Add tests for critical flows and a production build check in CI.
6. Deploy to a preview environment and verify caching, headers, and logs before launch.

## Outputs

A deployable app skeleton with one complete vertical slice, tests, and preview deployment.

## Limits and pitfalls

Meta-framework conventions change between majors: pin versions, read migration guides before upgrading, and avoid fighting the framework's data model.

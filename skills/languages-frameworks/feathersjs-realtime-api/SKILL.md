---
name: feathersjs-realtime-api
description: "Use when: building an application with FeathersJS Realtime API, using services, hooks, channels, and database adapters."
license: MIT
---

# FeathersJS Realtime API

Category: languages-frameworks

## When to use

Building an application with FeathersJS Realtime API, using services, hooks, channels, and database adapters.

## Inputs

App requirements, data sources, hosting target, auth needs, and team familiarity.

## Steps

1. Scaffold with the official starter for FeathersJS Realtime API and delete demo code before adding features.
2. Design routes and data loading around services, hooks, channels, and database adapters so server and client responsibilities stay clear.
3. Add environment-variable handling with a committed example file and no real secrets.
4. Implement one vertical slice end to end, including error and loading states, before broadening scope.
5. Add tests for critical flows and a production build check in CI.
6. Deploy to a preview environment and verify caching, headers, and logs before launch.

## Outputs

A deployable app skeleton with one complete vertical slice, tests, and preview deployment.

## Limits and pitfalls

Meta-framework conventions change between majors: pin versions, read migration guides before upgrading, and avoid fighting the framework's data model.

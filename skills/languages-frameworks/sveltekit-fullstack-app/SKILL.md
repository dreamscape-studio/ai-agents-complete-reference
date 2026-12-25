---
name: sveltekit-fullstack-app
description: "Use when: building an application with SvelteKit Full-Stack App, using file routing, load functions, form actions, and adapters."
license: MIT
---

# SvelteKit Full-Stack App

Category: languages-frameworks

## When to use

Building an application with SvelteKit Full-Stack App, using file routing, load functions, form actions, and adapters.

## Inputs

App requirements, data sources, hosting target, auth needs, and team familiarity.

## Steps

1. Scaffold with the official starter for SvelteKit Full-Stack App and delete demo code before adding features.
2. Design routes and data loading around file routing, load functions, form actions, and adapters so server and client responsibilities stay clear.
3. Add environment-variable handling with a committed example file and no real secrets.
4. Implement one vertical slice end to end, including error and loading states, before broadening scope.
5. Add tests for critical flows and a production build check in CI.
6. Deploy to a preview environment and verify caching, headers, and logs before launch.

## Outputs

A deployable app skeleton with one complete vertical slice, tests, and preview deployment.

## Limits and pitfalls

Meta-framework conventions change between majors: pin versions, read migration guides before upgrading, and avoid fighting the framework's data model.

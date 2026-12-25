---
name: react-router-data-routing
description: "Use when: a front-end feature using React Router Data Routing, covering loaders, actions, nested routes, and fetchers."
license: MIT
---

# React Router Data Routing

Category: languages-frameworks

## When to use

A front-end feature using React Router Data Routing, covering loaders, actions, nested routes, and fetchers.

## Inputs

Existing stack and bundler, target browsers or devices, design requirements, and performance budget.

## Steps

1. Install React Router Data Routing at a pinned version and confirm bundle-size impact before committing to it.
2. Build the smallest working example around loaders, actions, nested routes, and fetchers, then integrate it behind a clean component API.
3. Handle loading, empty, error, and resize states; libraries rarely cover these for you.
4. Test keyboard access, focus order, and reduced-motion preferences where the feature is interactive.
5. Measure performance on a mid-range device, not only a development machine.
6. Document props, events, and cleanup requirements so the integration can be maintained or replaced.

## Outputs

An integrated, accessible feature with measured performance and documented component API.

## Limits and pitfalls

Library examples assume ideal data: guard against empty and malformed inputs, dispose listeners and canvases on unmount, and watch major-version breaking changes.

---
name: sass-scss-stylesheet-architecture
description: "Use when: a front-end feature using Sass SCSS Stylesheet Architecture, covering mixins, functions, modules, and partial organization."
license: MIT
---

# Sass SCSS Stylesheet Architecture

Category: languages-frameworks

## When to use

A front-end feature using Sass SCSS Stylesheet Architecture, covering mixins, functions, modules, and partial organization.

## Inputs

Existing stack and bundler, target browsers or devices, design requirements, and performance budget.

## Steps

1. Install Sass SCSS Stylesheet Architecture at a pinned version and confirm bundle-size impact before committing to it.
2. Build the smallest working example around mixins, functions, modules, and partial organization, then integrate it behind a clean component API.
3. Handle loading, empty, error, and resize states; libraries rarely cover these for you.
4. Test keyboard access, focus order, and reduced-motion preferences where the feature is interactive.
5. Measure performance on a mid-range device, not only a development machine.
6. Document props, events, and cleanup requirements so the integration can be maintained or replaced.

## Outputs

An integrated, accessible feature with measured performance and documented component API.

## Limits and pitfalls

Library examples assume ideal data: guard against empty and malformed inputs, dispose listeners and canvases on unmount, and watch major-version breaking changes.

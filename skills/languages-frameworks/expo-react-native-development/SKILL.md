---
name: expo-react-native-development
description: "Use when: a front-end feature using Expo React Native Development, covering managed workflow, EAS build, and config plugins."
license: MIT
---

# Expo React Native Development

Category: languages-frameworks

## When to use

A front-end feature using Expo React Native Development, covering managed workflow, EAS build, and config plugins.

## Inputs

Existing stack and bundler, target browsers or devices, design requirements, and performance budget.

## Steps

1. Install Expo React Native Development at a pinned version and confirm bundle-size impact before committing to it.
2. Build the smallest working example around managed workflow, EAS build, and config plugins, then integrate it behind a clean component API.
3. Handle loading, empty, error, and resize states; libraries rarely cover these for you.
4. Test keyboard access, focus order, and reduced-motion preferences where the feature is interactive.
5. Measure performance on a mid-range device, not only a development machine.
6. Document props, events, and cleanup requirements so the integration can be maintained or replaced.

## Outputs

An integrated, accessible feature with measured performance and documented component API.

## Limits and pitfalls

Library examples assume ideal data: guard against empty and malformed inputs, dispose listeners and canvases on unmount, and watch major-version breaking changes.

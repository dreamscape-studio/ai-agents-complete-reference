---
name: nativescript-mobile-development
description: "Use when: building for mobile or desktop with NativeScript Mobile Development, covering native APIs, Angular/Vue flavors, and plugins."
license: MIT
---

# NativeScript Mobile Development

Category: languages-frameworks

## When to use

Building for mobile or desktop with NativeScript Mobile Development, covering native APIs, Angular/Vue flavors, and plugins.

## Inputs

Target OS versions, device range, design assets, store requirements, and backend dependencies.

## Steps

1. Create the project with NativeScript Mobile Development and run it on a real device or simulator before writing features.
2. Build navigation and state around native APIs, Angular/Vue flavors, and plugins, handling rotation, resizing, and interruptions.
3. Request permissions only at the moment of use, with a clear in-app explanation first.
4. Test offline behavior, slow networks, and low-memory conditions deliberately.
5. Add crash reporting and basic analytics with privacy disclosures matching store declarations.
6. Prepare store metadata, screenshots, and signing early so release is not blocked at the end.

## Outputs

A device-tested build with permission flows, offline handling, and store-ready metadata.

## Limits and pitfalls

Simulator success is not device success: test on low-end hardware, respect platform review guidelines, and never ship debug signing or embedded secrets.

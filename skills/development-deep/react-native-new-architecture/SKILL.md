---
name: react-native-new-architecture
description: "Use when: React Native app migration to Fabric and TurboModules."
license: MIT
---

# React Native New Architecture

Category: mobile

## When to use

React Native app migration to Fabric and TurboModules. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Rn version
- Native modules
- Library compatibility

## Steps

1. Upgrade RN incrementally following upgrade helper diffs.
2. Enable new architecture flags and test screens for layout shifts.
3. Migrate native modules to TurboModule specs with codegen.
4. Replace bridge-heavy libraries with JSI-based alternatives.
5. Profile startup with Hermes bytecode and RAM bundles.
6. Test on low-end Android devices for memory regressions.

## Outputs

- New architecture enabled with performance evidence.

## Limits and pitfalls

- Some libraries lag; audit before committing to upgrade.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

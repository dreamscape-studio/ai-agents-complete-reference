---
name: xamarin-maui-migration
description: "Use when: Migrating Xamarin.Forms app to .NET MAUI."
license: MIT
---

# Xamarin Maui Migration

Category: mobile

## When to use

Migrating Xamarin.Forms app to .NET MAUI. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Renderers
- Plugins
- Target platforms

## Steps

1. Run .NET Upgrade Assistant and fix project structure.
2. Replace custom renderers with handlers architecture.
3. Audit plugins for MAUI-compatible versions.
4. Migrate navigation and DI to MAUI Shell and builder pattern.
5. Test platform specifics: permissions, lifecycle, notifications.
6. Plan store submission as update preserving signing identity.

## Outputs

- MAUI app feature-parity with Xamarin version.

## Limits and pitfalls

- Some Xamarin plugins abandoned; budget replacements.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

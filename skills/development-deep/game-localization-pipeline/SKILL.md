---
name: game-localization-pipeline
description: "Use when: Game text localisation without breaking UI layout."
license: MIT
---

# Game Localization Pipeline

Category: game

## When to use

Game text localisation without breaking UI layout. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- String count
- Languages
- Font coverage

## Steps

1. Externalise strings to keys with context comments for translators.
2. Use ICU MessageFormat for plurals and gender variants.
3. Test pseudo-localisation expanding text 40 percent.
4. Ensure fonts cover target scripts; subset per language.
5. RTL layout mirroring for Arabic and Hebrew UI.
6. Automate string extraction and missing-key checks in CI.

## Outputs

- Localisation pipeline with pseudo-loc testing.

## Limits and pitfalls

- Hardcoded strings discovered late delay every language launch.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

---
name: i18n-setup
description: "Use when: App must support multiple languages without string chaos."
license: MIT
---

# i18n Setup

## When to use

App must support multiple languages without string chaos.

## Inputs

Target locales; string inventory; plural/date/number needs.

## Steps

1. Extract strings to keys with context comments for translators
2. Use locale-aware plural, date, number, currency formatting
3. Design layouts for text expansion and RTL mirroring
4. Fallback chain for missing translations
5. Pseudo-localization test to catch hard-coded strings

## Output

Internationalization foundation with pseudo-loc test.

## Quality checks

- No hard-coded UI strings
- plurals correct
- RTL layout verified

## Limits

Concatenating translated fragments breaks grammar in most languages.

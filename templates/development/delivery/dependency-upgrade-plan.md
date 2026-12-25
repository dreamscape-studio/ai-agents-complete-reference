# Dependency Upgrade Plan Template

Source: original
Author: ai-agents-complete-reference contributors
Licence: MIT

Category: development / delivery

## Purpose

Upgrade a library or runtime without breaking production.

## When to Use

For major version upgrades.

## Template

Copy this section, replace every `[bracketed placeholder]`, and delete rows that do not apply.

### 1. Current and target versions

[exact]

### 2. Breaking changes

[relevant ones listed]

### 3. Code changes needed

[files affected]

### 4. Test strategy

[suites and manual checks]

### 5. Rollout

[staging then production]

### 6. Rollback

[pin previous version steps]

## Example / Filling Guidance

Example: changelog reviewed, only two breaking changes touch our code, both covered by tests.

## Quality Checklist

- [ ] Every `[bracketed placeholder]` is replaced or deliberately removed
- [ ] "Current and target versions" is complete enough for a reader with no prior context
- [ ] "Rollback" names a clear owner, date, or next step where relevant
- [ ] Commands, versions, and paths are exact and copy-pasteable
- [ ] Secrets, tokens, and private data are absent
- [ ] Spelling of names, numbers, and links was checked against the source

---
name: ruby-gem-dependency-resolution
description: "Use when: Bundler conflicts block Ruby upgrades."
license: MIT
---

# Ruby Gem Dependency Resolution

Category: languages

## When to use

Bundler conflicts block Ruby upgrades. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Gemfile
- Ruby version
- Native extensions

## Steps

1. Pin Ruby version in Gemfile and .ruby-version together.
2. Update one gem at a time with bundle update --conservative.
3. Read gem changelogs for Ruby version floor changes.
4. Use bundle outdated --strict to plan upgrade batches.
5. Rebuild native extensions after Ruby minor upgrades.
6. Commit Gemfile.lock for applications, not libraries.

## Outputs

- Resolved bundle with documented upgrade steps.

## Limits and pitfalls

- Platform-specific lock entries break other OS installs; add platforms explicitly.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

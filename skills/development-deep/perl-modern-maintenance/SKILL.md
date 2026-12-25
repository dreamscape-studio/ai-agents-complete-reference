---
name: perl-modern-maintenance
description: "Use when: Legacy Perl scripts need safe incremental improvement."
license: MIT
---

# Perl Modern Maintenance

Category: languages

## When to use

Legacy Perl scripts need safe incremental improvement. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Perl version
- Test coverage
- Cpan deps

## Steps

1. Enable strict and warnings file by file, fixing fallout.
2. Add Test::More tests around current behaviour before refactoring.
3. Replace two-arg open with three-arg and lexical filehandles.
4. Use Carton or cpanfile to pin dependencies.
5. Run perlcritic at gentle severity for obvious hazards.
6. Extract modules with Exporter only for reused functions.

## Outputs

- Characterised legacy Perl safe to change.

## Limits and pitfalls

- Regex-heavy code needs example corpora before any rewrite.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

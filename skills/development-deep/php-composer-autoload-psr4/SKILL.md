---
name: php-composer-autoload-psr4
description: "Use when: PHP project autoloading fails in production but works locally."
license: MIT
---

# PHP Composer Autoload Psr4

Category: languages

## When to use

PHP project autoloading fails in production but works locally. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Composer.json
- Directory layout
- Case sensitivity

## Steps

1. Map PSR-4 namespaces to directories matching case exactly.
2. Run composer dump-autoload --optimize for production builds.
3. Never commit vendor; lock file is the source of truth.
4. Use classmap authoritative mode only when dynamic loading is absent.
5. Check platform requirements with composer check-platform-reqs.
6. Test on case-sensitive filesystem before deploying from macOS.

## Outputs

- Deterministic autoloading across environments.

## Limits and pitfalls

- Optimised autoloader must be regenerated after adding classes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

---
name: flutter-go-router-navigation
description: "Use when: Flutter declarative routing with deep links."
license: MIT
---

# Flutter Go Router Navigation

Category: platforms

## When to use

Flutter declarative routing with deep links. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Routes
- Auth redirects
- Shell navigation

## Steps

1. GoRouter route tree with named routes and path params.
2. Redirect logic for auth state with refreshListenable.
3. ShellRoute for bottom navigation persistent scaffold.
4. Deep link testing Android/iOS intent handling.
5. Error builder for unknown routes graceful page.
6. State restoration for navigation stack.

## Outputs

- Declarative Flutter routing with auth guards.

## Limits and pitfalls

- Redirect loops common when auth state async.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

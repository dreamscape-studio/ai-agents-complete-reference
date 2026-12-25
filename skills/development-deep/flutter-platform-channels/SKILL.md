---
name: flutter-platform-channels
description: "Use when: Flutter needs native APIs beyond plugins."
license: MIT
---

# Flutter Platform Channels

Category: mobile

## When to use

Flutter needs native APIs beyond plugins. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Native capability
- Android/ios code
- Data types

## Steps

1. Define MethodChannel contract with typed arguments map.
2. Implement Kotlin and Swift handlers with error codes.
3. Use EventChannel for streams like sensors.
4. Handle platform exceptions as PlatformException in Dart.
5. Consider Pigeon codegen for type-safe channel APIs.
6. Test channel with mock handlers in widget tests.

## Outputs

- Typed platform channel with error mapping.

## Limits and pitfalls

- Channel calls are async; UI must handle latency and failure.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

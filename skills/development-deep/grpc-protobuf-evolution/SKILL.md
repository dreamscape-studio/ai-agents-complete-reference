---
name: grpc-protobuf-evolution
description: "Use when: Protobuf schema changes break deployed clients."
license: MIT
---

# gRPC Protobuf Evolution

Category: backend

## When to use

Protobuf schema changes break deployed clients. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Proto files
- Field usage
- Client versions

## Steps

1. Never reuse field numbers; reserve removed numbers and names.
2. Add fields as optional with sensible zero-value semantics.
3. Use buf breaking change detection in CI.
4. Version packages v1, v2 for incompatible redesigns.
5. Test old client against new server in contract suite.
6. Document deprecation windows per field.

## Outputs

- Backward-compatible proto evolution enforced.

## Limits and pitfalls

- Renaming fields breaks JSON transcoding even if wire-safe.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

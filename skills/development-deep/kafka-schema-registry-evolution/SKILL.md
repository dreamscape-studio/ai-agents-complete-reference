---
name: kafka-schema-registry-evolution
description: "Use when: Kafka message schema changes break consumers."
license: MIT
---

# Kafka Schema Registry Evolution

Category: databases

## When to use

Kafka message schema changes break consumers. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Schema format avro/json schema
- Compatibility mode

## Steps

1. Register schemas with BACKWARD compatibility checks in CI.
2. Add fields with defaults; never rename or retype.
3. Use subject naming strategy per topic value/key.
4. Test consumer against previous schema versions.
5. Plan major version topics for breaking changes.
6. Document schema ownership per producing team.

## Outputs

- Evolvable Kafka schemas with registry gates.

## Limits and pitfalls

- Compatibility modes protect readers or writers, choose consciously.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

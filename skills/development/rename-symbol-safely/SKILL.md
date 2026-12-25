---
name: rename-symbol-safely
description: "Use when: A name misleads or no longer matches the domain concept."
license: MIT
---

# Rename Symbol Safely

## When to use

A name misleads or no longer matches the domain concept.

## Inputs

Definition; references; serialized/reflected uses; API surface.

## Steps

1. Search text, reflection, serialization, config, string lookups for old name
2. Decide if public API needs a deprecation alias
3. Rename via tooling in one step, not substring replace
4. Re-run build, tests, snapshot/schema checks embedding the name
5. Grep old name; explain every remaining hit

## Output

Renamed symbol, zero unexplained old references.

## Quality checks

- Build/tests green
- payloads still parse
- alias present if external API

## Limits

Never rename persisted keys or wire fields without a migration plan.

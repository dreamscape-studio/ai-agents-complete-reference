---
name: python-cli-typer-design
description: "Use when: Building a Python CLI users can script reliably."
license: MIT
---

# Python CLI Typer Design

Category: languages

## When to use

Building a Python CLI users can script reliably. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Command list
- Config sources
- Exit-code expectations

## Steps

1. Define Typer commands with typed options and help text per argument.
2. Return exit codes: 0 success, 2 usage, 1 runtime failure.
3. Send human output to stdout and logs/progress to stderr.
4. Add --json flag for machine consumption and test its schema.
5. Read config precedence: flag over env var over config file over default.
6. Test with CliRunner including error paths and --help snapshots.

## Outputs

- Scriptable CLI with stable JSON mode and exit codes.

## Limits and pitfalls

- Rich formatting breaks piping; disable colour when not a TTY.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

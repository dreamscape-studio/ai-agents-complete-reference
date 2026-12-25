---
name: rust-cli-clap-design
description: "Use when: Rust CLI ergonomics and error messages."
license: MIT
---

# Rust CLI Clap Design

Category: languages

## When to use

Rust CLI ergonomics and error messages. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Commands
- Config file
- Shell completions

## Steps

1. Clap derive API with help headings and examples.
2. Subcommands grouped; global flags consistent position.
3. Exit codes and stderr diagnostics with miette or anyhow context.
4. Generate shell completions and man pages in build.
5. Config precedence flags over env over file.
6. Snapshot test help output and error messages.

## Outputs

- Polished Rust CLI with completions.

## Limits and pitfalls

- Clap version upgrades change help formatting snapshots.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

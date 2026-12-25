---
name: deno-permissions-model
description: "Use when: Running untrusted or semi-trusted scripts with Deno."
license: MIT
---

# Deno Permissions Model

Category: languages

## When to use

Running untrusted or semi-trusted scripts with Deno. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Script capabilities needed
- Network and file access list

## Steps

1. Grant least privilege: --allow-read scoped to specific paths.
2. Deny network by default; allowlist hosts with --allow-net=host.
3. Use deno task definitions so permission flags live in version control.
4. Audit imports from URL specifiers and pin versions in deno.lock.
5. Compile with deno compile only after permission flags are final.
6. Test that removing each permission fails loudly, not silently.

## Outputs

- Least-privilege Deno run configuration.

## Limits and pitfalls

- --allow-all in CI scripts defeats the entire model.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

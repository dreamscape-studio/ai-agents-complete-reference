---
name: wordpress-plugin-development
description: "Use when: WordPress plugin built securely and update-safe."
license: MIT
---

# WordPress Plugin Development

Category: backend

## When to use

WordPress plugin built securely and update-safe. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Plugin features
- Hooks
- Admin ui
- Distribution

## Steps

1. Prefix all functions/classes or use namespaces.
2. Nonce and capability checks on every form/AJAX handler.
3. Escape output esc_html/esc_attr; sanitise input on save.
4. Use $wpdb prepare for custom queries.
5. Activation/deactivation hooks for tables and options cleanup.
6. Test against latest WordPress and PHP versions.

## Outputs

- Secure WordPress plugin following coding standards.

## Limits and pitfalls

- Direct file access guards ABSPATH check required.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

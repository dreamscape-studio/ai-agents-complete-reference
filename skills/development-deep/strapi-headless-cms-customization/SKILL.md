---
name: strapi-headless-cms-customization
description: "Use when: Strapi headless CMS content modelling and APIs."
license: MIT
---

# Strapi Headless Cms Customization

Category: backend

## When to use

Strapi headless CMS content modelling and APIs. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Content types
- Roles
- Frontend consumers

## Steps

1. Content types modelled with relations and components reuse.
2. Roles permissions per content type least privilege.
3. Lifecycle hooks for slug generation and cache purge.
4. Custom controllers only where generated API insufficient.
5. Media library with CDN provider configuration.
6. Preview mode draft/publish workflow for editors.

## Outputs

- Headless CMS with governed content model.

## Limits and pitfalls

- CMS customisation deep hooks complicate upgrades.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

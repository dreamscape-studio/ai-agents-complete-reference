---
name: flask-application-factory
description: "Use when: Flask app globals block testing and multiple configs."
license: MIT
---

# Flask Application Factory

Category: backend

## When to use

Flask app globals block testing and multiple configs. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Extensions
- Blueprints
- Config environments

## Steps

1. Wrap creation in create_app(config) factory function.
2. Initialise extensions with init_app pattern, no app import cycles.
3. Register blueprints per domain with url_prefix.
4. Load config from env classes: dev, test, prod.
5. Create fresh app per test module with in-memory DB.
6. Use flask --app factory discovery in deployment.

## Outputs

- Testable Flask app with environment configs.

## Limits and pitfalls

- Module-level app objects force single configuration forever.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

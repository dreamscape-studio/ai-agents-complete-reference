---
name: python-django-rest-framework
description: "Use when: Django REST Framework API design and permissions."
license: MIT
---

# Python Django Rest Framework

Category: backend

## When to use

Django REST Framework API design and permissions. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Serializers
- Viewsets
- Auth
- Pagination

## Steps

1. Serializers validate input; keep business logic in services.
2. Permission classes per viewset action granularity.
3. Pagination default with max page size enforced.
4. Filtering via django-filter backends declared explicitly.
5. Version serializers when response shape changes.
6. Test API with APITestCase and force_authenticate.

## Outputs

- DRF API with permission and pagination discipline.

## Limits and pitfalls

- ModelSerializer exposing all fields leaks internal data.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

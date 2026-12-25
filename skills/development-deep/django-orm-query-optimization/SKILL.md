---
name: django-orm-query-optimization
description: "Use when: Django views issue hundreds of queries per page."
license: MIT
---

# Django ORM Query Optimization

Category: backend

## When to use

Django views issue hundreds of queries per page. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Views
- Querysets
- Django-debug-toolbar output

## Steps

1. Find N+1 with debug toolbar or assertNumQueries tests.
2. Apply select_related for FK, prefetch_related for M2M/reverse.
3. Annotate aggregates in DB instead of Python loops.
4. Use only/defer for wide tables on list views.
5. Add indexes via Meta.indexes matching filter+order.
6. Paginate querysets; never materialise unbounded lists.

## Outputs

- Query count bounded and tested per view.

## Limits and pitfalls

- Prefetching everything wastes memory; measure per view.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

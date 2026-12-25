---
name: recommendation-system-cold-start
description: "Use when: Recommender fails for new users and items."
license: MIT
---

# Recommendation System Cold Start

Category: ml-data

## When to use

Recommender fails for new users and items. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Interaction data
- Item metadata
- Surfaces

## Steps

1. Content-based fallback using item metadata similarity.
2. Onboarding preference elicitation for new users.
3. Popularity within segment as safe default ranking.
4. Explore/exploit bandits for new item exposure.
5. Two-tower model when interaction volume justifies.
6. Evaluate with time-split offline and A/B online.

## Outputs

- Cold-start strategy layered over core recommender.

## Limits and pitfalls

- Offline metrics reward popularity bias; watch diversity.
- Verify versions against the project's pinned toolchain before applying version-specific advice.

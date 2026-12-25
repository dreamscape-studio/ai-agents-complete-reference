#!/usr/bin/env python3
# family_meal_portions.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 family_meal_portions.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Ingredient scaling for a family meal.

Usage: python3 family_meal_portions.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    factor=a.family_servings/a.base_servings
    return f"scale_factor: {factor:.2f}\ningredient_grams_needed: {a.ingredient_grams*factor:.0f}\nper_person_grams: {a.ingredient_grams*factor/a.family_servings:.0f}"


def main():
    p = argparse.ArgumentParser(description='Ingredient scaling for a family meal')
    p.add_argument("--base-servings", type=float, default=4, help='Recipe servings')
    p.add_argument("--family-servings", type=float, default=6, help='Servings needed')
    p.add_argument("--ingredient-grams", type=float, default=500, help='Ingredient grams in recipe')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()

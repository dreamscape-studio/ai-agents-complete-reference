#!/usr/bin/env python3
"""Rotate household meals across days without immediate repeats.

Give meals as arguments or a file (one per line); prints a plan for N
days that avoids serving the same meal on consecutive days and spreads
repeats evenly. Preserves meal-rotation knowledge after Ollie's meal
help ended with its 2026-11-06 shutdown. Stdlib only.
"""
import argparse

DEFAULT = ["pasta bake", "stir fry", "soup and bread", "tacos", "curry", "omelettes", "roast vegetables"]

def rotate(meals, days):
    plan, last = [], None
    pool = list(meals)
    for _ in range(days):
        # pick the meal used least recently that is not yesterday's
        candidates = [m for m in pool if m != last] or pool
        def distance(m):
            return plan[::-1].index(m) if m in plan else 999
        choice = max(candidates, key=distance)
        plan.append(choice); last = choice
    return plan

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--days", type=int, default=7)
    p.add_argument("--file", help="meals file, one per line")
    p.add_argument("meals", nargs="*", help="meal names (default: illustrative set)")
    a = p.parse_args(argv)
    meals = a.meals or ([l.strip() for l in open(a.file, encoding="utf-8") if l.strip()] if a.file else DEFAULT)
    if len(meals) < 2:
        p.error("provide at least two meals")
    for i, meal in enumerate(rotate(meals, a.days), 1):
        print(f"Day {i}: {meal}")
    print("\nCheck dietary constraints and pantry staples separately; rotation is not nutrition advice.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Meal cost per person and per week."""
import argparse
def main():
    p=argparse.ArgumentParser(description="Meal cost per person")
    p.add_argument("--meal-cost",type=float,default=18.0)
    p.add_argument("--people",type=int,default=4)
    p.add_argument("--meals-per-week",type=int,default=5)
    a=p.parse_args(); per=a.meal_cost/a.people
    print(f"Per person: {per:.2f}; weekly for {a.people}: {a.meal_cost*a.meals_per_week:.2f}")
if __name__=="__main__": main()

#!/usr/bin/env python3
"""Build a stranger-ready Ultra human-errand brief; refuses missing caps."""
import argparse

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--goal", required=True)
    p.add_argument("--cap", type=float, required=True, help="hard total cap incl. fees/tips")
    p.add_argument("--window", required=True, help="date/time window with timezone")
    p.add_argument("--substitutions", default="none without asking me")
    p.add_argument("--evidence", default="confirmation number and itemised receipt")
    a = p.parse_args()
    if a.cap <= 0: p.error("--cap must be positive")
    print(f"Errand: {a.goal}")
    print(f"Window: {a.window}")
    print(f"Hard cap (incl. fees/tips): {a.cap:.2f}. Stop and ask if exceeded.")
    print(f"Substitutions: {a.substitutions}")
    print(f"Evidence required: {a.evidence}")

if __name__ == "__main__": main()

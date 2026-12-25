#!/usr/bin/env python3
"""Annualise recurring charges and total the load.

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse
FACTORS = {"weekly": 52, "monthly": 12, "quarterly": 4, "yearly": 1, "daily": 365}
def main():
    p = argparse.ArgumentParser(description="Annualise subscriptions. Example: --sub Music:9:monthly --sub Gym:30:monthly")
    p.add_argument("--sub", action="append", required=True, help="name:amount:cadence")
    args = p.parse_args(); total = 0.0
    for spec in args.sub:
        name, amount, cadence = spec.rsplit(":", 2)
        if cadence not in FACTORS: raise SystemExit(f"unknown cadence {cadence}; use {sorted(FACTORS)}")
        yearly = float(amount) * FACTORS[cadence]; total += yearly
        print(f"{name}: {float(amount):.2f}/{cadence} = {yearly:.2f}/year")
    print(f"total yearly recurring load: {total:.2f} ({total/12:.2f}/month equivalent)")
if __name__ == "__main__": main()

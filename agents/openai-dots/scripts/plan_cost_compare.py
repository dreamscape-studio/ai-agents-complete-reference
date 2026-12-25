#!/usr/bin/env python3
"""Compare dated ChatGPT plan prices you enter.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It annualises monthly and annual-billing seat prices for a team size.
"""
import argparse

def run(args):
    plans = [("Plus", 20, None), ("Pro from", 100, None),
             ("Business Standard", 25, 20), ("Business Premium", 125, 100)]
    for name, monthly, annual in plans:
        per = annual if (annual and args.annual) else monthly
        print(f"{name}: ${per}/user/month x {args.seats} = ${per*args.seats}/month "
              f"(${per*args.seats*12}/year) [verify current pricing]")
    return 0

def main():
    p = argparse.ArgumentParser(description="Compare dated ChatGPT plan prices you enter. It annualises monthly and annual-billing seat prices for a team size.")
    p.add_argument("--seats", type=int, required=True, help="number of seats")
    p.add_argument("--annual", action="store_true", help="use annual-billing prices where known")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Check reset readiness answers before deleting a dot.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It asks via flags whether results saved, tasks listed, and consequences understood.
"""
import argparse

def run(args):
    checks = [("results saved", args.saved), ("separate tasks listed", args.tasks),
              ("consequences understood", args.understood)]
    for name, ok in checks:
        print(f"{'OK ' if ok else 'MISSING'} {name}")
    return 0 if all(ok for _, ok in checks) else 1

def main():
    p = argparse.ArgumentParser(description="Check reset readiness answers before deleting a dot. It asks via flags whether results saved, tasks listed, and consequences understood.")
    p.add_argument("--saved", action="store_true", help="results saved flag")
    p.add_argument("--tasks", action="store_true", help="separate tasks listed flag")
    p.add_argument("--understood", action="store_true", help="consequences understood flag")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()

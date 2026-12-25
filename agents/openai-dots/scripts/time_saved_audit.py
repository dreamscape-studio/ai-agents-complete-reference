#!/usr/bin/env python3
"""Audit time saved versus review time.

Original utility for people delegating to an OpenAI dot. Standard library
only, offline, no credentials, no destructive actions. Checked 2026-12-25.
It net minutes per workflow from runs, minutes saved, and review minutes.
"""
import argparse

def run(args):
    net = args.runs * (args.saved - args.review)
    print(f"net minutes: {net} over {args.runs} runs "
          f"({args.saved} saved, {args.review} review each)")
    return 0

def main():
    p = argparse.ArgumentParser(description="Audit time saved versus review time. It net minutes per workflow from runs, minutes saved, and review minutes.")
    p.add_argument("--runs", type=int, required=True, help="number of runs")
    p.add_argument("--saved", type=float, required=True, help="minutes saved per run")
    p.add_argument("--review", type=float, required=True, help="review minutes per run")
    args = p.parse_args()
    raise SystemExit(run(args))

if __name__ == "__main__":
    main()

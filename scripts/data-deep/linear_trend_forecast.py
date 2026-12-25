#!/usr/bin/env python3
# linear_trend_forecast.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 linear_trend_forecast.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Linear trend slope and next-period forecast.

Usage: python3 linear_trend_forecast.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import statistics
    ys=[float(x) for x in a.numbers.split(",")]; xs=list(range(1,len(ys)+1))
    mx,my=statistics.mean(xs),statistics.mean(ys)
    slope=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
    intercept=my-slope*mx
    return f"slope_per_period: {slope:.2f}\nintercept: {intercept:.2f}\nnext_period_forecast: {intercept+slope*(len(ys)+1):.2f}"


def main():
    p = argparse.ArgumentParser(description='Linear trend slope and next-period forecast')
    p.add_argument("--numbers", type=str, default='120,135,128,142,155,160', help='Comma-separated numbers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# growth_rate_series.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 growth_rate_series.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Period growth rates and compound growth of a series.

Usage: python3 growth_rate_series.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    xs=[float(x) for x in a.numbers.split(",")]
    rates=[round((xs[i]/xs[i-1]-1)*100,1) for i in range(1,len(xs))]
    cagr=((xs[-1]/xs[0])**(1/(len(xs)-1))-1)*100
    return f"series: {xs}\ngrowth_percent_each_period: {rates}\ncompound_growth_per_period_percent: {cagr:.2f}"


def main():
    p = argparse.ArgumentParser(description='Period growth rates and compound growth of a series')
    p.add_argument("--numbers", type=str, default='100,112,108,125,140', help='Comma-separated numbers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()

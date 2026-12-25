#!/usr/bin/env python3
# variance_population_sample.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 variance_population_sample.py --help
# Safety: local only; no network, no deletion, no external commands, no secrets;
#         print-only, writes nothing.
"""Population and sample variance and standard deviation.

Usage: python3 variance_population_sample.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse


def run(a):
    import statistics
    xs=[float(x) for x in a.numbers.split(",")]
    return f"mean: {statistics.mean(xs):.2f}\npopulation_variance: {statistics.pvariance(xs):.2f}\nsample_variance: {statistics.variance(xs):.2f}\npopulation_sd: {statistics.pstdev(xs):.2f}\nsample_sd: {statistics.stdev(xs):.2f}"


def main():
    p = argparse.ArgumentParser(description='Population and sample variance and standard deviation')
    p.add_argument("--numbers", type=str, default='8,10,12,14,16,18', help='Comma-separated numbers')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()

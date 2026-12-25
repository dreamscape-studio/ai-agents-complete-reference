#!/usr/bin/env python3
"""Fit a least-squares line and report slope, intercept and R squared

Usage: python3 linear_regression_least_squares.py [--help] [options]
Runs with sensible demo defaults when called with no arguments.
Source: original
Licence: MIT
Safety: offline, standard library only, print-only; no network, no
deletion, no secrets, and no writing outside stdout.
"""
import argparse
import math
import re
import statistics
from collections import Counter
from datetime import date, timedelta


def run(a):
    pts=[tuple(map(float,p.split(":"))) for p in a.points.split(",")]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; mx=statistics.mean(xs); my=statistics.mean(ys)
    slope=sum((x-mx)*(y-my) for x,y in pts)/sum((x-mx)**2 for x in xs)
    inter=my-slope*mx; ss_res=sum((y-(slope*x+inter))**2 for x,y in pts)
    ss_tot=sum((y-my)**2 for y in ys)
    return f"slope: {slope:.6f}\nintercept: {inter:.6f}\nR^2: {1-ss_res/ss_tot:.6f}" 


def main():
    p = argparse.ArgumentParser(description='Fit a least-squares line and report slope, intercept and R squared')
    p.add_argument("--points", type=str, default='1:2,2:3.9,3:6.1,4:8.2,5:9.8', help='x:y pairs, comma separated')
    a = p.parse_args()
    print(run(a))


if __name__ == "__main__":
    main()

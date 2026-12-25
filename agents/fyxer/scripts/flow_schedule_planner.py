#!/usr/bin/env python3
"""Estimate monthly Flow runs and credits from a weekday schedule.

Safe, standard-library only, offline, read-only. Original, MIT licence.
Checked against Fyxer pricing facts on 2026-12-25 where relevant.
"""
import argparse

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--flows',type=int,default=1);parser.add_argument('--days-per-month',type=int,default=22)
    a = parser.parse_args()
    runs=a.flows*a.days_per_month;print(f'{runs} runs/month, {runs*5} credits/month at 5 credits per run')

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Estimate parallel cloud machines needed for a batch (Pay as you go documents up to 5 at once).

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Estimate parallel cloud machines needed for a batch (Pay as you go documents up to 5 at once).')
    p.add_argument('--tasks',type=int,required=True); p.add_argument('--minutes-per-task',type=float,required=True); p.add_argument('--window-minutes',type=float,required=True)
    a = p.parse_args()
    import math; need=math.ceil(a.tasks*a.minutes_per_task/a.window_minutes)
    print(f'Machines needed for window: {need}')
    print('Within documented Pay-as-you-go limit of 5 simultaneous cloud computers.' if need<=5 else 'Exceeds 5: queue tasks, widen window, or evaluate Unlimited/Enterprise.')

if __name__ == "__main__":
    main()

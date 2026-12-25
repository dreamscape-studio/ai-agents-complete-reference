#!/usr/bin/env python3
"""Explain partial vs binary benchmark scores (e.g. vendor-reported OSWorld figures).

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Explain partial vs binary benchmark scores (e.g. vendor-reported OSWorld figures).')
    p.add_argument('--partial',type=float,required=True); p.add_argument('--binary',type=float,required=True); p.add_argument('--cost-per-task',type=float,default=None)
    a = p.parse_args()
    print(f'Partial score {a.partial}% = average progress credit, NOT task success.')
    print(f'Binary score {a.binary}% = strict full-completion rate.')
    print(f'Gap {a.partial-a.binary:.1f} points = work that got partway and still needs review.')
    if a.cost_per_task: print(f'Average cost ${a.cost_per_task:.2f}/task is a benchmark API-cost figure, not a product quote.')

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Route recurring tasks between Free Quota-eligible modes and credit modes."""
import argparse,sys

def main():
    p=argparse.ArgumentParser(description="Classify recurring tasks as quota-eligible drafts or credit-worthy finals.")
    p.add_argument("--task",action="append",required=True,metavar="NAME:KIND:RUNS",help="KIND is draft, summary, final or media; repeatable")
    p.add_argument("--quota-cap",type=int,default=20,help="weekly quota-eligible runs you budget for")
    a=p.parse_args(); quota=credit=0
    for raw in a.task:
        name,kind,runs=raw.rsplit(":",2); runs=int(runs)
        route="quota" if kind in ("draft","summary") else "credits"
        if route=="quota": quota+=runs
        else: credit+=runs
        print(f"{name}: {kind} x{runs} -> {route}")
    print(f"quota_runs={quota} cap={a.quota_cap} over_by={max(0,quota-a.quota_cap)} credit_runs={credit}")
if __name__=="__main__": main()

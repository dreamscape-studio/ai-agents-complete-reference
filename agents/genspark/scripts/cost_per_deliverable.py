#!/usr/bin/env python3
"""Compute credits and money per accepted deliverable."""
import argparse,sys

def main():
    p=argparse.ArgumentParser(description="Unit economics: credits and plan money per accepted deliverable.")
    p.add_argument("--credits",type=float,required=True); p.add_argument("--accepted",type=int,required=True)
    p.add_argument("--plan-cost",type=float,default=0.0,help="money paid for the period; use your in-product figure")
    a=p.parse_args()
    if a.accepted<=0: p.error("--accepted must be positive")
    print(f"credits_per_deliverable={a.credits/a.accepted:.0f}")
    if a.plan_cost: print(f"money_per_deliverable={a.plan_cost/a.accepted:.2f}")
if __name__=="__main__": main()

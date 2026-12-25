#!/usr/bin/env python3
# Estimate Manus task credits from user-calibrated base rates (not official pricing).
import argparse
def main():
    p=argparse.ArgumentParser(description="Estimate credit range for a multi-phase Manus task from your own calibrated rates.")
    p.add_argument("--research-lanes",type=int,default=3,help="parallel research lanes")
    p.add_argument("--lane-credits",type=float,default=400,help="your observed credits per research lane")
    p.add_argument("--build-steps",type=int,default=5,help="build or production steps")
    p.add_argument("--step-credits",type=float,default=250,help="your observed credits per build step")
    p.add_argument("--revision-rounds",type=int,default=1,help="planned revision rounds")
    p.add_argument("--revision-fraction",type=float,default=0.25,help="revision cost as fraction of subtotal")
    p.add_argument("--reserve-fraction",type=float,default=0.2,help="reserve fraction added on top")
    a=p.parse_args()
    research=a.research_lanes*a.lane_credits
    build=a.build_steps*a.step_credits
    revisions=(research+build)*a.revision_fraction*a.revision_rounds
    subtotal=research+build+revisions
    reserve=subtotal*a.reserve_fraction
    print(f"research: {research:.0f} credits ({a.research_lanes} lanes)")
    print(f"build:    {build:.0f} credits ({a.build_steps} steps)")
    print(f"revisions:{revisions:.0f} credits ({a.revision_rounds} rounds)")
    print(f"reserve:  {reserve:.0f} credits")
    print(f"ceiling to write into the brief: {subtotal+reserve:.0f} credits")
    print(f"80-percent warning point: {(subtotal+reserve)*0.8:.0f} credits")
    print("Note: rates are user-calibrated; no fixed official per-task price is assumed.")
if __name__=="__main__": main()

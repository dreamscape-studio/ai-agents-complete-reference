#!/usr/bin/env python3
"""Honest weekly value: time saved minus review time, vs total Lindy cost inputs."""
import argparse
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--hours-saved",type=float,required=True)
    p.add_argument("--review-hours",type=float,default=0.0)
    p.add_argument("--hourly-value",type=float,required=True)
    p.add_argument("--weekly-cost",type=float,required=True,help="seats+credits+top-ups share for the week")
    a=p.parse_args(); net=(a.hours_saved-a.review_hours)*a.hourly_value-a.weekly_cost
    print(f"net weekly value = {net:.2f} ({'positive' if net>0 else 'negative: narrow or cancel'})")
    return 0
if __name__=="__main__": raise SystemExit(main())

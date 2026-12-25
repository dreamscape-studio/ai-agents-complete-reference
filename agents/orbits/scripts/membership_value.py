#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Estimate membership value per hour saved."""
import argparse
def main():
    p=argparse.ArgumentParser(description="Membership cost per hour saved")
    p.add_argument("--price",type=float,default=9.99)
    p.add_argument("--hours-saved",type=float,default=4.0)
    a=p.parse_args()
    if a.hours_saved<=0: print("No hours saved: membership is not earning"); return
    print(f"Cost per hour saved: {a.price/a.hours_saved:.2f}")
if __name__=="__main__": main()

#!/usr/bin/env python3
# Format numbered revision points with must-fix separation.
import argparse
def main():
    p=argparse.ArgumentParser(description="Print a numbered revision brief from must-fix and optional points.")
    p.add_argument("--deliverable",default="Shortlist report v1")
    p.add_argument("--must",default="fix unsourced price in table 2,add dates to all claims",help="comma-separated must-fix points")
    p.add_argument("--optional",default="shorten introduction",help="comma-separated optional points")
    p.add_argument("--ceiling",type=int,default=600,help="credit ceiling for this pass")
    a=p.parse_args()
    print(f"# Revision request: {a.deliverable} (ceiling {a.ceiling} credits)\n## Must fix")
    for i,x in enumerate([s.strip() for s in a.must.split(",") if s.strip()],1): print(f"{i}. {x} - state what changed and where.")
    print("## Optional")
    for i,x in enumerate([s.strip() for s in a.optional.split(",") if s.strip()],1): print(f"{i}. {x}")
    print("\nMake no other changes; list any point you cannot address and why.")
if __name__=="__main__": main()

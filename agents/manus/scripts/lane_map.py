#!/usr/bin/env python3
# Build a Wide Research lane map; duplicate lane names are flagged.
import argparse
def main():
    p=argparse.ArgumentParser(description="Print a lane map for parallel Wide Research.")
    p.add_argument("--decision",default="Choose a vendor")
    p.add_argument("--lanes",default="pricing model,data handling,exit terms",help="comma-separated lanes")
    p.add_argument("--source-class",default="primary vendor documentation")
    a=p.parse_args()
    lanes=[x.strip() for x in a.lanes.split(",") if x.strip()]
    dupes={x for x in lanes if lanes.count(x)>1}
    print(f"# Lane map: {a.decision}\n")
    print("| Lane | Sub-question | Source class | Exclusions |")
    print("|---|---|---|---|")
    for lane in lanes:
        print(f"| {lane} | What does the evidence say about {lane}? | {a.source_class} | promotional summaries |")
    print("\nMerge owner: name one person. Conflict rule: report conflicts, never average them.")
    if dupes: print("WARNING duplicate lanes:",", ".join(sorted(dupes)))
if __name__=="__main__": main()

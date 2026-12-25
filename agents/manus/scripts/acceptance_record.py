#!/usr/bin/env python3
# Build an acceptance-test record from criteria.
import argparse
def main():
    p=argparse.ArgumentParser(description="Print an acceptance record; not-run stays distinct from pass.")
    p.add_argument("--deliverable",default="Competitor shortlist report")
    p.add_argument("--criteria",default="every price sourced and dated,conflicts reported not averaged,NOT VERIFIED items marked",help="comma-separated criteria")
    a=p.parse_args()
    print(f"# Acceptance record: {a.deliverable}\n")
    print("| Criterion | Method | Evidence | Result (pass/fail/not-run) |")
    print("|---|---|---|---|")
    for c in [x.strip() for x in a.criteria.split(",") if x.strip()]:
        print(f"| {c} | inspect artefact |  | not-run |")
    print("\nRule: no criterion passes on the builder's summary alone.")
if __name__=="__main__": main()

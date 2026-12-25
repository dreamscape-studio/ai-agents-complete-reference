#!/usr/bin/env python3
# Build a deliverable specification with acceptance tests.
import argparse
def main():
    p=argparse.ArgumentParser(description="Print a deliverable spec a stranger could mark pass or fail.")
    p.add_argument("--artefact",default="Competitor shortlist report")
    p.add_argument("--audience",default="decision maker choosing a vendor")
    p.add_argument("--format",default="Markdown report plus source table")
    p.add_argument("--tests",default="every claim sourced and dated,conflicts reported,assumptions listed",help="comma-separated acceptance tests")
    a=p.parse_args()
    print(f"# Spec: {a.artefact}\n- Audience: {a.audience}\n- Format: {a.format}\n")
    print("## Acceptance tests")
    for t in [x.strip() for x in a.tests.split(",") if x.strip()]: print(f"- [ ] {t}")
    print("\n## Rejection criteria\nUnsourced load-bearing claims, invented figures, or missing NOT VERIFIED markers.")
if __name__=="__main__": main()

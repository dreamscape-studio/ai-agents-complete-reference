#!/usr/bin/env python3
# Build a Manus long-run delegation brief (Markdown) from fields.
import argparse
def main():
    p=argparse.ArgumentParser(description="Print a Markdown delegation brief for a long Manus task.")
    p.add_argument("--goal",default="Produce a sourced competitor shortlist")
    p.add_argument("--ceiling",type=int,default=3000,help="credit ceiling")
    p.add_argument("--stages",default="research, synthesis, draft, revision",help="comma-separated stages")
    p.add_argument("--forbidden",default="publishing, contacting anyone, spending money")
    p.add_argument("--evidence",default="source table with dates and links")
    a=p.parse_args()
    print(f"# Brief: {a.goal}\n")
    print(f"- Credit ceiling: {a.ceiling} (pause and report at {int(a.ceiling*0.8)})")
    print(f"- Forbidden without approval: {a.forbidden}")
    print(f"- Evidence of done: {a.evidence}\n")
    print("## Stages (each ends in an inspectable artefact)")
    for i,s in enumerate([x.strip() for x in a.stages.split(",") if x.strip()],1):
        print(f"{i}. {s} - output artefact, credits used, checkpoint decision")
    print("\n## Salvage rule\nIf stopped early, report completed stages, partial output worth keeping, and credits spent. Do not restart without approval.")
if __name__=="__main__": main()

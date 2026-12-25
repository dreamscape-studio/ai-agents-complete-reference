#!/usr/bin/env python3
# Build a checkpoint schedule: stage:action pairs, gates before irreversible actions.
import argparse
IRREVERSIBLE=("publish","send","pay","delete","deploy","merge","contact")
def main():
    p=argparse.ArgumentParser(description="Print checkpoints; irreversible actions get a human gate before them.")
    p.add_argument("--stages",default="research:collect sources,draft:write report,publish:post report",help="comma-separated stage:action pairs")
    a=p.parse_args()
    for pair in [x.strip() for x in a.stages.split(",") if x.strip()]:
        stage,_,action=pair.partition(":")
        gate="HUMAN GATE BEFORE" if any(w in action.lower() for w in IRREVERSIBLE) else "inspect artefact"
        print(f"{stage}: {action} -> {gate}; default if no reply: stop")
if __name__=="__main__": main()

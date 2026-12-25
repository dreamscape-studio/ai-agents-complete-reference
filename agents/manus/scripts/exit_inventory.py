#!/usr/bin/env python3
# Build an exit inventory: artefacts, accounts and automations to copy out or revoke.
import argparse
def main():
    p=argparse.ArgumentParser(description="Print an exit-readiness inventory table.")
    p.add_argument("--artefacts",default="final reports,briefs,source tables")
    p.add_argument("--accounts",default="Drive,Slack,GitHub")
    p.add_argument("--automations",default="competitor watch,mail triage")
    a=p.parse_args()
    print("| Item | Type | Copy outside Manus? | Revoke/stop step | Verified |")
    print("|---|---|---|---|---|")
    for kind,items in (("artefact",a.artefacts),("account",a.accounts),("automation",a.automations)):
        for item in [x.strip() for x in items.split(",") if x.strip()]:
            print(f"| {item} | {kind} |  |  | [ ] |")
    print("\nGoal: continue the work with another tool within one day.")
if __name__=="__main__": main()

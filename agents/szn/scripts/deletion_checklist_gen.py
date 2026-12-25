#!/usr/bin/env python3
"""Generate a deletion/exit checklist from connections CSV:
account,scope,revoke. Prints markdown; writes only if --output given."""
import argparse, csv, sys
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file"); p.add_argument("--output")
    a=p.parse_args(); lines=["# Deletion and exit checklist",""]
    with open(a.csv_file,newline="",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            lines.append(f"- [ ] Revoke {row['account']} (scope: {row.get('scope','?')}) "
                         f"via: {row.get('revoke','record steps')}")
    lines += ["- [ ] Save open tasks and confirmations outside szn",
              "- [ ] Remove payment methods and confirm cancellation",
              "- [ ] Request task/account deletion and record confirmation"]
    text="\n".join(lines)+"\n"
    if a.output:
        open(a.output,"w",encoding="utf-8").write(text); print("wrote",a.output)
    else: print(text,end="")
    return 0
if __name__=="__main__": sys.exit(main())

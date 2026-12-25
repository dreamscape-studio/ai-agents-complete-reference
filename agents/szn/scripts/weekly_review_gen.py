#!/usr/bin/env python3
"""Generate a weekly review sheet from task CSV:
date,task,cost,verdict,evidence. Prints markdown unless --output given."""
import argparse, csv, sys
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file"); p.add_argument("--output")
    a=p.parse_args(); rows=list(csv.DictReader(open(a.csv_file,newline="",encoding="utf-8")))
    total=sum(float(r["cost"]) for r in rows if (r.get("cost") or "").strip())
    lines=["# Weekly review","",f"Tasks: {len(rows)}",f"Total cost: {total:.2f}","",
           "| Date | Task | Cost | Verdict | Evidence |","|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r.get('date','')} | {r.get('task','')} | {r.get('cost','')} "
                     f"| {r.get('verdict','')} | {r.get('evidence','')} |")
    lines += ["","- [ ] Messages sent reviewed","- [ ] Memory corrections made",
              "- [ ] Unused access revoked","- [ ] One rule tightened"]
    text="\n".join(lines)+"\n"
    if a.output:
        open(a.output,"w",encoding="utf-8").write(text); print("wrote",a.output)
    else: print(text,end="")
    return 0
if __name__=="__main__": sys.exit(main())

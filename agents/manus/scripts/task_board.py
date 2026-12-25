#!/usr/bin/env python3
# Check CSV task board: lane,output,ceiling for collisions and total ceiling.
import argparse,csv,io
DEMO="lane,output,ceiling\npricing,pricing.md,800\ndata handling,data.md,800\nexit terms,pricing.md,600\n"
def main():
    p=argparse.ArgumentParser(description="Flag parallel tasks writing the same output; total the combined ceiling.")
    p.add_argument("csvfile",nargs="?",help="CSV board (demo data if omitted)")
    a=p.parse_args()
    text=open(a.csvfile,encoding="utf-8").read() if a.csvfile else DEMO
    rows=list(csv.DictReader(io.StringIO(text)))
    seen={}
    for r in rows:
        if r["output"] in seen: print(f"COLLISION: lanes '{seen[r['output']]}' and '{r['lane']}' both write {r['output']}")
        seen[r["output"]]=r["lane"]
    print(f"combined credit ceiling across lanes: {sum(float(r['ceiling']) for r in rows):.0f}")
    print("Name one merge owner for the combined output.")
if __name__=="__main__": main()

#!/usr/bin/env python3
# Summarise credits per deliverable from CSV: deliverable,credits,status
import argparse,csv,io,sys
DEMO="deliverable,credits,status\nshortlist report,2400,finished\nslide deck,1100,finished\nabandoned prototype,900,abandoned\n"
def main():
    p=argparse.ArgumentParser(description="Total credits per deliverable; abandoned runs are reported, not hidden.")
    p.add_argument("csvfile",nargs="?",help="CSV with deliverable,credits,status (demo data if omitted)")
    a=p.parse_args()
    text=open(a.csvfile,encoding="utf-8").read() if a.csvfile else DEMO
    rows=list(csv.DictReader(io.StringIO(text)))
    finished=sum(float(r["credits"]) for r in rows if r["status"].strip()=="finished")
    abandoned=sum(float(r["credits"]) for r in rows if r["status"].strip()!="finished")
    done=[r for r in rows if r["status"].strip()=="finished"]
    for r in rows: print(f"{r['deliverable']}: {float(r['credits']):.0f} credits ({r['status']})")
    print(f"finished total: {finished:.0f}; abandoned total: {abandoned:.0f}")
    if done: print(f"true unit cost per finished deliverable: {(finished+abandoned)/len(done):.0f} credits")
if __name__=="__main__": main()

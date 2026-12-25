#!/usr/bin/env python3
"""Allocate a Genspark credit allowance across deliverable types with a reserve."""
import argparse,sys

def main():
    p=argparse.ArgumentParser(description="Allocate credits across deliverable types, holding a reserve.")
    p.add_argument("--allowance",type=float,required=True,help="monthly credit allowance from your plan")
    p.add_argument("--reserve-pct",type=float,default=15.0,help="percent held back for reruns (default 15)")
    p.add_argument("--item",action="append",default=[],metavar="NAME=WEIGHT",help="deliverable type and weight; repeatable")
    a=p.parse_args()
    if a.allowance<=0 or not 0<=a.reserve_pct<100: p.error("allowance must be positive and reserve-pct in [0,100)")
    items=[]
    for raw in a.item or ["decks=3","sheets=2","docs=2","research=3"]:
        if "=" not in raw: p.error(f"bad --item {raw!r}, expected NAME=WEIGHT")
        n,w=raw.rsplit("=",1); items.append((n,float(w)))
    total=sum(w for _,w in items); usable=a.allowance*(1-a.reserve_pct/100)
    print(f"allowance={a.allowance:.0f} reserve={a.allowance-usable:.0f} usable={usable:.0f}")
    for n,w in items: print(f"{n}: {usable*w/total:.0f} credits ({w/total:.0%} of usable)")
if __name__=="__main__": main()

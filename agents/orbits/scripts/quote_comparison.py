#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Rank provider quotes by true total including exclusions."""
import argparse
def main():
    p=argparse.ArgumentParser(description="Compare quotes by true total")
    p.add_argument("quotes",nargs="*",default=["Alpha:900:100","Beta:800:350","Gamma:950:0"],help="name:price:exclusions_cost")
    a=p.parse_args(); rows=[]
    for q in a.quotes:
        n,price,ex=q.split(":"); rows.append((float(price)+float(ex),n,float(price),float(ex)))
    for total,n,price,ex in sorted(rows): print(f"{n}: true total {total:.2f} (price {price:.2f} + exclusions {ex:.2f})")
if __name__=="__main__": main()

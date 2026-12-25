#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Flag shared items whose names suggest private content."""
import argparse
KEYWORDS=["password","salary","medical","surprise","bank","diagnosis"]
def main():
    p=argparse.ArgumentParser(description="Audit shared item names for private keywords")
    p.add_argument("items",nargs="*",default=["Grocery list","Surprise party plan","School calendar","Bank appointment"])
    a=p.parse_args()
    for it in a.items:
        hits=[k for k in KEYWORDS if k in it.lower()]
        print(f"{it}: { 'REVIEW ' +str(hits) if hits else 'ok'}")
if __name__=="__main__": main()

#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Group list items under [Section] headings and count them."""
import argparse, collections
def main():
    p=argparse.ArgumentParser(description="Parse sectioned list")
    p.add_argument("lines",nargs="*",default=["[Produce]","apples","spinach","[Dairy]","milk"])
    a=p.parse_args(); sec="General"; counts=collections.Counter()
    for line in a.lines:
        if line.startswith("[") and line.endswith("]"): sec=line[1:-1]
        else: counts[sec]+=1; print(f"{sec}: {line}")
    print("Counts:",dict(counts))
if __name__=="__main__": main()

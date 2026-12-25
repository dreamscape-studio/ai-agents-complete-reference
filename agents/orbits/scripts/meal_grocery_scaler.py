#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Scale recipe ingredient quantities between serving counts."""
import argparse
def main():
    p=argparse.ArgumentParser(description="Scale ingredient quantities")
    p.add_argument("--from-servings",type=float,default=4)
    p.add_argument("--to-servings",type=float,default=6)
    p.add_argument("--ingredients",default="rice:300,beans:400,cheese:100")
    a=p.parse_args(); f=a.to_servings/a.from_servings
    for part in a.ingredients.split(","):
        name,qty=part.split(":"); print(f"{name}: {float(qty)*f:.0f}")
if __name__=="__main__": main()

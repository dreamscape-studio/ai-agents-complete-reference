#!/usr/bin/env python3
"""Scale recipe quantities for a bigger or smaller household. Lines: ingredient,amount,unit
Example: printf "rice,200,g\neggs,2,\n" | recipe_scaler.py --from-servings 4 --to-servings 6
"""
import argparse,sys
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--from-servings",type=float,required=True)
    p.add_argument("--to-servings",type=float,required=True); a=p.parse_args()
    factor=a.to_servings/a.from_servings
    for line in sys.stdin:
        if line.strip():
            name,amt,unit=[x.strip() for x in line.strip().split(",")]
            scaled=float(amt)*factor
            print(f"{name}: {scaled:.1f} {unit}".rstrip())
    print(f"Scaled x{factor:.2f}; check seasoning and cooking time separately")
if __name__=="__main__": main()

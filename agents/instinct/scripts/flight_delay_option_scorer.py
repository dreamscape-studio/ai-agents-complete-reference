#!/usr/bin/env python3
# Flight delay option scorer - Rank rebooking options by arrival, cost, and baggage handling.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def main():
    p = argparse.ArgumentParser(description="Rank flight rebooking options: arrival first, then cost, then baggage.")
    p.add_argument("--option", action="append", required=True, metavar="NAME:ARRIVAL_MIN:EXTRA_COST:BAGS",
                   help="Repeat per option. ARRIVAL_MIN = minutes from now until arrival; BAGS 1 if bags travel with you")
    p.add_argument("--deadline-min", type=int, default=0, help="Latest acceptable arrival, minutes from now (0 = none)")
    a = p.parse_args()
    rows = []
    for raw in a.option:
        name, arr, cost, bags = raw.rsplit(":", 3)
        rows.append((name, int(arr), float(cost), bags == "1"))
    def score(r):
        name, arr, cost, bags = r
        s = arr + cost * 2 + (0 if bags else 90)
        if a.deadline_min and arr > a.deadline_min: s += 10000
        return s
    for name, arr, cost, bags in sorted(rows, key=score):
        late = " MISSES DEADLINE" if a.deadline_min and arr > a.deadline_min else ""
        print(f"{name:<28} arrives in {arr} min  extra cost {cost:.2f}  bags {'with you' if bags else 'separated'}{late}")
    print("\nFirst check whether the airline must rebook you free before paying for any option.")
    return 0
if __name__ == "__main__": sys.exit(main())

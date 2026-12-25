#!/usr/bin/env python3
"""Family packing list by traveller, nights and weather.
Example: packing_list.py --travellers Mia:8,Alex:35 --nights 5 --weather cold
"""
import argparse,math
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--travellers",required=True)
    p.add_argument("--nights",type=int,default=3); p.add_argument("--weather",choices=["hot","mild","cold"],default="mild"); a=p.parse_args()
    print("Documents and medication first: passports/ID, medication, chargers, payment card")
    for t in a.travellers.split(","):
        name,_,age=t.partition(":"); age=int(age or 30)
        tops=min(a.nights+1,7); bottoms=max(2,math.ceil(a.nights/2))
        extra="swimwear, sun hat" if a.weather=="hot" else ("warm coat, gloves, thermal layer" if a.weather=="cold" else "light jacket")
        child=", comfort toy, snacks, entertainment" if age<12 else ""
        print(f"{name}: {tops} tops, {bottoms} bottoms, {a.nights+1} underwear/socks, sleepwear, {extra}{child}")
    print("Home shutdown: bins out, locks, heating, pet/plant cover confirmed")
if __name__=="__main__": main()

#!/usr/bin/env python3
"""Find free slots inside working hours from busy intervals given as HH:MM-HH:MM pairs."""
import argparse
def to_min(t):
    h, m = (int(x) for x in t.split(":")); return h*60+m
def to_str(m): return f"{m//60:02d}:{m%60:02d}"
def free_slots(busy, start, end, duration):
    intervals = sorted((to_min(a), to_min(b)) for a, b in (x.split("-") for x in busy))
    slots, cursor = [], to_min(start)
    for a, b in intervals + [(to_min(end), to_min(end))]:
        if a - cursor >= duration:
            slots.append((to_str(cursor), to_str(a)))
        cursor = max(cursor, b)
    return slots
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--busy", nargs="*", default=[], help="e.g. 09:00-10:00 13:00-14:30")
    p.add_argument("--start", default="09:00"); p.add_argument("--end", default="17:00")
    p.add_argument("--duration", type=int, default=30, help="minutes needed")
    a = p.parse_args()
    slots = free_slots(a.busy, a.start, a.end, a.duration)
    print("\n".join(f"{s}-{e}" for s, e in slots) or "No slot fits.")
    print("Send Doti your working hours and buffer; approve before any invite.")
if __name__ == "__main__":
    main()

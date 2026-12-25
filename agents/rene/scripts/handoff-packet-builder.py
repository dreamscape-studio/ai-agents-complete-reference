#!/usr/bin/env python3
"""Build an agent/person handoff packet; direct agent transfer NOT VERIFIED.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse
p=argparse.ArgumentParser(description="Print a self-contained handoff packet")
p.add_argument("--goal",required=True); p.add_argument("--constraints",default="")
p.add_argument("--evidence",default=""); p.add_argument("--gate",default="User approves sends/bookings")
a=p.parse_args()
print("# Handoff packet\n")
print(f"Goal: {a.goal}\nConstraints: {a.constraints}\nEvidence of done: {a.evidence}")
print(f"Approval gate: {a.gate}\nReport back: summary + uncertainties flagged, no guessing.")
print("\nNote: direct agent-to-agent transfer in Rene is NOT VERIFIED; this packet works pasted to a person or another agent.")

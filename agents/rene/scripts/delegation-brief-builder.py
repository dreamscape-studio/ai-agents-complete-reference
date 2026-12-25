#!/usr/bin/env python3
"""Build a delegation brief from command-line fields.

Original stdlib-only helper for the unofficial Rene reference (MIT).
General scheduling information only where health-adjacent; not medical advice.
"""

import argparse
p=argparse.ArgumentParser(description="Print a filled delegation brief")
p.add_argument("--goal",required=True); p.add_argument("--window",default="")
p.add_argument("--constraints",default=""); p.add_argument("--gate",default="Ask before sending, booking, or scheduling")
p.add_argument("--evidence",default="Confirmation details I can check in under a minute")
a=p.parse_args()
print(f"Goal: {a.goal}\nWindow: {a.window}\nConstraints: {a.constraints}")
print(f"Approval gate: {a.gate}\nEvidence of done: {a.evidence}")
print("Fallback: report the two closest options and stop.")

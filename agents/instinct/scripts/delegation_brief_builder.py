#!/usr/bin/env python3
# Delegation brief builder - Build a complete Instinct delegation brief from goal, constraints, gate, evidence, and fallback.
# Original helper for the Instinct reference. Python 3 standard library only;
# no network, no credentials, no destructive actions. Run with --help for usage.
import argparse, sys
def main():
    p = argparse.ArgumentParser(description="Build a delegation brief for Instinct: goal, constraints, approval gate, evidence, fallback.")
    p.add_argument("--goal", required=True, help="Outcome in one sentence, e.g. 'Book a table for two Friday evening'")
    p.add_argument("--constraints", default="", help="Dates, budget, people, must-nots")
    p.add_argument("--gate", default="", help="Step that waits for your approval, e.g. 'confirming or paying'")
    p.add_argument("--evidence", default="", help="Proof of done, e.g. 'confirmation reference and cancellation terms'")
    p.add_argument("--fallback", default="stop and report the closest options", help="What to do if the first option fails")
    p.add_argument("--report-by", default="", help="When to report back, with timezone")
    a = p.parse_args()
    missing = [n for n, v in [("constraints", a.constraints), ("gate", a.gate), ("evidence", a.evidence)] if not v]
    print("Goal: " + a.goal)
    print("Constraints: " + (a.constraints or "MISSING"))
    print("Approval gate: " + (a.gate or "MISSING - nothing may spend, send, book, or cancel without a gate"))
    print("Evidence of done: " + (a.evidence or "MISSING - demand a reference you can verify"))
    print("Fallback: " + a.fallback)
    if a.report_by: print("Report back by: " + a.report_by)
    if missing:
        print("\nWarning: brief is incomplete, missing: " + ", ".join(missing), file=sys.stderr)
        return 2
    print("\nBrief complete. Paste it into your chosen Instinct channel.")
    return 0
if __name__ == "__main__": sys.exit(main())
